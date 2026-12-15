"""Create (or schedule) blog posts in Sanity.

Edit the `posts` list below, then:
  python3 scripts/sanity-posts.py            # dry run: print the mutation JSON
  python3 scripts/sanity-posts.py --publish  # send to Sanity (production dataset)
  python3 scripts/sanity-posts.py --publish --since=2026-12-21  # only posts dated on/after that day

Scheduling: the site only shows posts whose publishedAt <= now() (src/lib/queries.ts),
so a future publishedAt (e.g. "2026-12-16T01:00:00.000Z" = 1:00 AM Ghana time) acts as a schedule.
Uses createOrReplace with fixed _ids, so re-running updates the same posts instead of duplicating.
Reads NEXT_PUBLIC_SANITY_PROJECT_ID, NEXT_PUBLIC_SANITY_DATASET and SANITY_API_WRITE_TOKEN
from the environment or .env.local.
"""
import json, os, secrets, sys, datetime, urllib.request
from pathlib import Path

def k(): return secrets.token_hex(6)

IMG = {
    "lobby": "image-3e78b31f0eabab989cc75e9447cb90b1d592c9d9-1080x720-jpg",
    "deluxe_lounge": "image-5e92ebc8918435d52ebaadfc0aa2c3544aef5f22-1080x810-jpg",
    "deluxe_bed": "image-7e986794cac8d6fea0e0ed49aa7d411160c37633-1080x810-jpg",
    "conference": "image-6d4a100a39d2f93f13a8ee81754f9ffb73cf5b3c-1080x710-jpg",
    "entrance": "image-6d61c8d103ac5d8c9f5b72b04c48786a5d66ea3d-1080x810-jpg",
    "pavilion": "image-846b5048a62a9b147462fecbb6633bec1e4604ab-1080x810-jpg",
    "exec": "image-87368dde15a7730fc2bad2d6d3b0ead0153fa570-1080x810-jpg",
    "exec_int": "image-884d8a60e37f984d668d04b0a8c287db1a5e4541-1080x810-jpg",
    "laundry": "image-890a6a37db74cccac0590c648087d248e10ad505-1080x720-jpg",
    "exterior": "image-ed886848d71d99c73ba75b402548a65ad3ba8d51-1080x720-jpg",
    "hut": "image-f8a76a42d7f2d47d6c974630b80c29b3942ddcca-1080x810-jpg",
}

def span(text, marks=None): return {"_key": k(), "_type": "span", "marks": marks or [], "text": text}
def block(style, children, li=False):
    b = {"_key": k(), "_type": "block", "children": children, "markDefs": [], "style": style}
    if li: b.update(listItem="bullet", level=1)
    return b
def p(t): return block("normal", [span(t)])
def h2(t): return block("h2", [span(t)])
def li(bold, t): return block("normal", [span(bold, ["strong"]), span(t)], li=True)
def img(name, alt, caption):
    return {"_key": k(), "_type": "image", "alt": alt, "caption": caption,
            "asset": {"_type": "reference", "_ref": IMG[name]}}
def ref(_id): return {"_key": k(), "_type": "reference", "_ref": _id}

CONTACT = ("Call or WhatsApp our 24/7 front desk on +233 53 047 0113 (backup: +233 50 536 7267), "
           "email royalsolwezilodge@gmail.com, or use the Reserve Your Stay page (/book) to send a pre-filled WhatsApp request.")

now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")

posts = [
 dict(
  _id="post-christmas-homecoming-agona-swedru-2026",
  publishedAt="2026-12-15T05:47:14.000Z",
  title="Coming Home for Christmas? Book Your Agona Swedru Stay Early",
  slug="christmas-homecoming-accommodation-agona-swedru",
  cover=("exterior", "Royal Solwezi Lodge guest building in Agona Swedru ready for festive-season guests"),
  excerpt="December brings families home to Agona Swedru. Here is why booking your festive-season room early matters, and how to secure Executive, Deluxe, or Standard rooms directly.",
  categories=["Lodge News", "Agona Swedru"],
  tags=["Christmas 2026", "Detty December", "Homecoming", "Agona Swedru", "Festive Booking"],
  seoTitle="Christmas Homecoming Stays in Agona Swedru | Royal Solwezi Lodge",
  seoDescription="Travelling home to Agona Swedru for Christmas? Secure an Executive, Deluxe, or Standard room early via WhatsApp at Royal Solwezi Lodge.",
  related=["cf6bd6ac-7c05-4ce5-a959-7b99aa8cd241", "a74574d7-fce4-49f2-a754-3f2fb9f8e07f"],
  body=[
   p("Every December, Agona Swedru fills with returning sons and daughters, visiting relatives, and friends travelling in from Accra, Kumasi, and abroad. Family homes get crowded quickly, and the town's guest rooms are booked up just as fast. If you are coming home for Christmas, planning where you will sleep is the first thing to sort out."),
   h2("Why Book Your Festive Room Early"),
   p("Royal Solwezi Lodge has 17 guest rooms in total. During the Christmas and New Year period, those rooms are shared between holidaymakers, wedding and funeral guests, and travellers passing through the Central Region. Booking a few weeks ahead means you can choose the exact room type you want and line up rooms for relatives arriving on the same dates."),
   img("deluxe_bed", "Air-conditioned Deluxe Room with king bed at Royal Solwezi Lodge", "Our air-conditioned Deluxe Rooms, with king beds, are a favourite for festive-season couples"),
   h2("Choosing the Right Room for the Holidays"),
   li("Executive Room: ", "air conditioning, a queen bed, satellite TV, a work desk, and a tea and coffee kettle. Ideal if you need to answer emails between family visits."),
   li("Deluxe Room: ", "our most spacious category, with a king bed, a lounge armchair, a smart TV, and a minibar fridge for keeping festive drinks cold."),
   li("Standard Room: ", "a budget-friendly, fan-cooled room with a double bed and private bathroom. A good choice for younger relatives or longer stays."),
   h2("Settle In and Enjoy the Season"),
   p("Check-in is from 1:00 PM and check-out is by 12:00 PM. If you are arriving early on Christmas Eve or leaving late on Boxing Day, message us and we will do our best to arrange it. Secure gated parking, standby power, and 24/7 security mean you can head out to family gatherings and come back to a calm, comfortable room."),
   img("hut", "Thatched Summer Hut and courtyard at Royal Solwezi Lodge", "Catch up with old friends over cold drinks at the Summer Hut"),
   p("Ready to reserve? " + CONTACT + " We accept MTN Mobile Money, Telecel Cash, bank transfers, and cash."),
  ]),
 dict(
  _id="post-end-of-year-staff-party-agona-swedru-2026",
  publishedAt="2026-12-16T01:00:00.000Z",
  title="Planning an End-of-Year Staff Party or Team Get-Together in Agona Swedru",
  slug="end-of-year-staff-party-corporate-venue-agona-swedru",
  cover=("conference", "Conference Room with presentation screen and seating at Royal Solwezi Lodge"),
  excerpt="Close the year with your team. How to combine our Conference Room, open-air Event Center, kitchen, and licensed bar into one relaxed end-of-year celebration.",
  categories=["Events", "Hospitality"],
  tags=["End of Year Party", "Staff Party", "Corporate Events", "Conference Room", "Agona Swedru"],
  seoTitle="End-of-Year Staff Party Venue in Agona Swedru | Royal Solwezi Lodge",
  seoDescription="Host your end-of-year staff party in Agona Swedru: a 30–40 seat Conference Room, an Event Center, a kitchen, a bar, and rooms for out-of-town staff.",
  related=["071cc88c-217c-4974-8a01-2329f2dc7d70", "b4708c6d-359d-41ea-ac29-ffccbef08530"],
  body=[
   p("December is when teams across the Central Region look back on the year, recognise hard work, and celebrate together. Whether you run a school, a church group, a bank branch, or a growing local business, Royal Solwezi Lodge lets you hold a review meeting and a celebration in one place."),
   h2("Morning: Year Review in the Conference Room"),
   p("Our Conference Room seats 30 to 40 people and has a presentation screen and projection facilities. You can run your annual review, awards, or planning session for the coming year without interruptions. Standby power keeps the projector and lights on through the whole session."),
   img("conference", "Conference Room set up for a corporate meeting at Royal Solwezi Lodge", "Run your end-of-year review or awards session in our Conference Room"),
   h2("Afternoon and Evening: Celebrate Outdoors"),
   li("Event Center: ", "a flexible open-air space for music, speeches, games, and dancing once the formal part of the day is over."),
   li("Kitchen & Licensed Bar: ", "authentic Ghanaian dishes, cold beers, cocktails, and soft drinks. Talk to us in advance about food for your group."),
   li("Summer Hut: ", "a shaded, breezy spot for quieter conversations away from the music."),
   h2("Rooms for Travelling Staff"),
   p("If colleagues are coming from other branches or regions, they can stay overnight in our Executive, Deluxe, or Standard rooms and travel home rested the next morning. Secure gated parking is free for all guests."),
   img("pavilion", "Open courtyard pavilion at Royal Solwezi Lodge", "Our open grounds work well for team photos and outdoor celebrations"),
   p("Dates in the second half of December go quickly. " + CONTACT),
  ]),
 dict(
  _id="post-festive-road-trip-accra-agona-swedru-2026",
  publishedAt="2026-12-17T01:00:00.000Z",
  title="Festive Season Road Trip: Tips for Driving From Accra to Agona Swedru",
  slug="festive-season-road-trip-accra-to-agona-swedru-tips",
  cover=("entrance", "Front entrance of Royal Solwezi Lodge in Agona Swedru"),
  excerpt="Holiday traffic on the Accra–Cape Coast road can turn a short drive into a long day. Practical timing, safety, and packing tips for a smooth trip to Agona Swedru.",
  categories=["Travel Tips", "Central Region Ghana"],
  tags=["Road Trip", "Accra to Swedru", "Holiday Traffic", "Kasoa", "Travel Safety"],
  seoTitle="Accra to Agona Swedru Holiday Driving Tips | Royal Solwezi Lodge",
  seoDescription="Driving from Accra to Agona Swedru this Christmas? Tips on beating Kasoa traffic, travel timing, safety, and a smooth late arrival at Royal Solwezi Lodge.",
  related=["fHGG8jlz3AMpTvCNByaJD5", "e6902068-9113-4caa-805c-fe111b66a812"],
  body=[
   p("The drive from Accra to Agona Swedru is usually quick and easy. In the days before Christmas, though, thousands of travellers use the same stretch of the Accra–Cape Coast highway, and the trip can take much longer than normal. A little planning keeps the journey stress-free."),
   h2("Time Your Departure"),
   li("Leave early: ", "setting off before 6:00 AM usually gets you through the busiest stretches around Kasoa before traffic builds up."),
   li("Avoid peak days: ", "if your dates are flexible, travel a few days before the 24th. Christmas Eve is usually the busiest day."),
   li("Allow extra time: ", "plan for a much longer journey than usual during the festive rush so you are not rushing on the road."),
   img("exterior", "Royal Solwezi Lodge building and grounds in Agona Swedru", "A comfortable room waits at the end of the drive"),
   h2("Stay Safe on the Road"),
   p("Service your vehicle before you go, especially the tyres, brakes, and coolant. Keep water and snacks in the car, carry some cash and Mobile Money balance for fuel and tolls, and take breaks on long stretches. Avoid driving tired. If you are arriving late, it is safer to stop and rest than to push on through the night."),
   h2("Arriving Late? We Are Open 24/7"),
   p("Our reception is open 24 hours a day, so a late arrival is never a problem. Message us your estimated arrival time on WhatsApp and we will be ready for you. Royal Solwezi Lodge is near the Ekwamkrom Police Barrier, and our fully walled compound has free, secure parking with 24/7 security personnel."),
   img("lobby", "Reception lobby and spiral staircase at Royal Solwezi Lodge", "Our 24/7 reception welcomes you whatever time you arrive"),
   p("Book your festive room before you set off. " + CONTACT),
  ]),
 dict(
  _id="post-long-holiday-stay-agona-swedru-2026",
  publishedAt="2026-12-18T01:00:00.000Z",
  title="Staying a Week or Longer Over the Holidays? Your Long-Stay Guide",
  slug="long-holiday-stay-guide-royal-solwezi-lodge-agona-swedru",
  cover=("laundry", "Guest laundry and ironing space at Royal Solwezi Lodge"),
  excerpt="From Christmas to the New Year, many guests stay for a week or more. How laundry, daily housekeeping, standby power, and Wi-Fi make a long stay feel like home.",
  categories=["Hospitality", "Travel Tips"],
  tags=["Long Stay", "Laundry Service", "Housekeeping", "Standby Power", "Holiday Stay"],
  seoTitle="Long Holiday Stays in Agona Swedru | Royal Solwezi Lodge",
  seoDescription="Spending Christmas to New Year in Agona Swedru? Laundry, daily housekeeping, standby power, and Wi-Fi make long stays at Royal Solwezi Lodge easy.",
  related=["206bd268-f75e-42ac-ad11-84fc5d7adc5a", "7687aa60-a8c8-40a4-98ec-892c6fee9720"],
  body=[
   p("For many visitors, the festive season is not a quick weekend trip. It runs from the days before Christmas until after the New Year, with family visits, church services, parties, and get-togethers almost every day. If you are staying a week or longer, the small comforts matter most."),
   h2("Pack Light: Laundry and Ironing On Site"),
   p("Our on-site laundry and dedicated ironing space mean you do not need to bring a new outfit for every occasion. Wash your clothes during your stay and press your kaba, kente, or Sunday best before church or a family event."),
   img("laundry", "Ironing space at Royal Solwezi Lodge", "Keep your festive outfits crisp with our dedicated ironing space"),
   h2("Everyday Comforts for a Longer Stay"),
   li("Daily housekeeping: ", "fresh linens and a tidy room every day, however busy your schedule."),
   li("Standby power: ", "lights, fans, and air conditioning keep running during power cuts."),
   li("Wi-Fi in every room: ", "stay connected with family abroad, stream, or catch up on work."),
   li("Kitchen & Bar: ", "Ghanaian meals and drinks on site for the days you would rather not go out."),
   h2("Pick a Room You Will Enjoy Coming Back To"),
   p("For longer stays, many guests choose our Deluxe Room, which has a lounge armchair, a minibar fridge, and extra space to unpack. Our fan-cooled Standard Rooms are the most economical option for extended visits."),
   img("deluxe_lounge", "Deluxe Room lounge corner at Royal Solwezi Lodge", "Extra space to relax makes a long stay feel like home"),
   p("Planning an extended festive stay? Tell us your dates and room preference. " + CONTACT),
  ]),
 dict(
  _id="post-family-christmas-gathering-agona-swedru-2026",
  publishedAt="2026-12-19T01:00:00.000Z",
  title="Hosting Your Family's Christmas or Year-End Gathering in Agona Swedru",
  slug="family-christmas-year-end-gathering-venue-agona-swedru",
  cover=("hut", "Summer Hut and courtyard gazebo at Royal Solwezi Lodge"),
  excerpt="A simple planning checklist for bringing the whole family together this Christmas, with rooms for travelling relatives, outdoor space, and food and drinks in one place.",
  categories=["Events", "Agona Swedru"],
  tags=["Family Gathering", "Christmas Party", "Event Center", "Summer Hut", "Group Booking"],
  seoTitle="Family Christmas Gathering Venue in Agona Swedru | Royal Solwezi Lodge",
  seoDescription="Plan your family's Christmas get-together at Royal Solwezi Lodge, Agona Swedru: rooms, an Event Center, a Summer Hut, a kitchen, and a bar.",
  related=["cf6bd6ac-7c05-4ce5-a959-7b99aa8cd241", "b4708c6d-359d-41ea-ac29-ffccbef08530"],
  body=[
   p("Christmas is the one time of year when the whole family can be in the same place. Instead of squeezing everyone into one house, more families in Agona Swedru are choosing a venue where relatives can eat, celebrate, and stay the night. Here is a simple checklist to help you plan."),
   h2("Your Family Gathering Checklist"),
   li("Fix the date and guest count: ", "decide early whether you are celebrating on Christmas Day, Boxing Day, or closer to the New Year, and how many people are coming."),
   li("Reserve rooms for travelling relatives: ", "with 17 rooms across Executive, Deluxe, and Standard categories, elderly relatives and families with children can stay on site instead of driving home late."),
   li("Choose your space: ", "our open-air Event Center suits larger gatherings, and the shaded Summer Hut is perfect for smaller groups."),
   li("Plan the food and drinks: ", "speak with us early about meals from our kitchen and drinks from our licensed bar."),
   img("pavilion", "Courtyard pavilion and open grounds at Royal Solwezi Lodge", "Our open grounds give the family room to gather, play, and take photos"),
   h2("Peace of Mind for Everyone"),
   p("A fully walled compound, free gated parking, 24/7 security, and standby power mean the celebration can carry on into the evening without worry. Children can play safely on the grounds while the adults catch up."),
   img("deluxe_bed", "Deluxe Room at Royal Solwezi Lodge", "When the party winds down, relatives are only a few steps from a comfortable bed"),
   p("Rooms and dates are filling up for the last weeks of the year. " + CONTACT + " We wish you and your family a joyful Christmas!"),
  ]),
 # ---- Batch 2: Dec 21–24 and Dec 28 – Jan 1 (1:00 AM GMT) ----
 dict(
  _id="post-last-minute-christmas-travel-checklist-2026",
  publishedAt="2026-12-21T01:00:00.000Z",
  title="Last-Minute Christmas Travel Checklist for Agona Swedru Visitors",
  slug="last-minute-christmas-travel-checklist-agona-swedru",
  cover=("entrance", "Front entrance of Royal Solwezi Lodge in Agona Swedru"),
  excerpt="Travelling to Agona Swedru this week? A quick checklist covering your booking, payments, packing, and arrival so nothing gets forgotten in the Christmas rush.",
  categories=["Travel Tips", "Agona Swedru"],
  tags=["Christmas Travel", "Packing Checklist", "Mobile Money", "Agona Swedru", "Holiday Planning"],
  seoTitle="Last-Minute Christmas Travel Checklist | Royal Solwezi Lodge",
  seoDescription="Heading to Agona Swedru for Christmas? Confirm your room, sort out Mobile Money payments, pack smart, and plan your arrival with this quick checklist.",
  related=["post-festive-road-trip-accra-agona-swedru-2026", "post-christmas-homecoming-agona-swedru-2026"],
  body=[
   p("With Christmas only days away, the to-do list grows quickly. If you are heading to Agona Swedru this week, run through this checklist before you leave so you can arrive relaxed and ready to celebrate."),
   h2("Before You Leave Home"),
   li("Confirm your booking: ", "send us a quick WhatsApp message with your name and dates to reconfirm your room and let us know your expected arrival time."),
   li("Sort out payment: ", "make sure your MTN Mobile Money or Telecel Cash wallet has enough balance, or arrange a bank transfer in advance. Cash is also accepted at the front desk."),
   li("Charge everything: ", "phones, power banks, and cameras. Our standby power keeps you charged once you arrive, but the journey can be long."),
   img("lobby", "Reception lobby and spiral staircase at Royal Solwezi Lodge", "Our 24/7 reception is ready for you, whatever time you arrive"),
   h2("What to Pack"),
   p("Pack for warm days and busy evenings: light clothing, an outfit for church or family gatherings, comfortable shoes, and any medication you need. On-site laundry and an ironing space mean you can pack less and still look your best all week."),
   h2("On Arrival"),
   p("Check-in is from 1:00 PM and check-out is by 12:00 PM. Our reception is open 24/7, so late arrivals are welcome. You will find us near the Ekwamkrom Police Barrier, with free secure parking inside our walled compound."),
   img("exec_int", "Executive Room interior with seating corner at Royal Solwezi Lodge", "Arrive to a clean, ready room and start your holiday right"),
   p(CONTACT),
  ]),
 dict(
  _id="post-book-christmas-stay-for-family-from-abroad-2026",
  publishedAt="2026-12-22T01:00:00.000Z",
  title="Living Abroad? How to Book a Christmas Stay for Family in Agona Swedru",
  slug="book-christmas-stay-for-family-agona-swedru-from-abroad",
  cover=("deluxe_lounge", "Deluxe Room lounge corner at Royal Solwezi Lodge"),
  excerpt="Can't make it home this year? You can still treat parents and relatives to a comfortable stay. How to book and pay for someone else's room at Royal Solwezi Lodge.",
  categories=["Lodge News", "Hospitality"],
  tags=["Diaspora", "Gift a Stay", "Book for Family", "WhatsApp Booking", "Agona Swedru"],
  seoTitle="Book a Christmas Stay for Family in Agona Swedru",
  seoDescription="Living abroad or in another city? Book and pay for a relative's room at Royal Solwezi Lodge in Agona Swedru, directly via WhatsApp.",
  related=["a74574d7-fce4-49f2-a754-3f2fb9f8e07f", "cf6bd6ac-7c05-4ce5-a959-7b99aa8cd241"],
  body=[
   p("Not everyone can travel home for Christmas. Work, visas, and flight prices keep many Ghanaians abroad or in other cities during the holidays. A comfortable room for your parents, grandparents, or visiting relatives is a thoughtful way to show you care, even from a distance."),
   h2("Booking on Someone Else's Behalf"),
   p("Send us a WhatsApp message on +233 53 047 0113 with the guest's name, their check-in and check-out dates, and the room type you prefer. Let us know you are booking for someone else and share their phone number, so our front desk can coordinate their arrival directly."),
   img("deluxe_bed", "Deluxe Room with king bed at Royal Solwezi Lodge", "Treat your loved ones to the space and comfort of a Deluxe Room"),
   h2("Which Room to Choose"),
   li("Deluxe Room: ", "our most spacious option, with a king bed, a lounge armchair, and a minibar fridge. A lovely treat for parents."),
   li("Executive Room: ", "air-conditioned comfort with a queen bed and satellite TV."),
   li("Standard Room: ", "a comfortable, fan-cooled room with a double bed and private bathroom, at a more economical rate."),
   h2("Paying From Afar"),
   p("You can pay by bank transfer, or a relative in Ghana can send MTN Mobile Money or Telecel Cash. Ask us for payment details when you confirm the booking, and keep the WhatsApp confirmation for your records."),
   p("Our 24/7 reception, daily housekeeping, standby power, and secure compound mean your loved ones are well looked after. " + CONTACT),
  ]),
 dict(
  _id="post-christmas-traditions-central-region-ghana-2026",
  publishedAt="2026-12-23T01:00:00.000Z",
  title="How Christmas Is Celebrated in Ghana's Central Region",
  slug="how-christmas-is-celebrated-central-region-ghana",
  cover=("pavilion", "Royal Solwezi Lodge courtyard pavilion in the Central Region of Ghana"),
  excerpt="Church services, family feasts, new clothes, and colourful street celebrations. A visitor's guide to experiencing a Central Region Christmas from Agona Swedru.",
  categories=["Central Region Ghana", "Agona Swedru"],
  tags=["Ghana Christmas", "Central Region", "Culture", "Church Services", "Festive Food"],
  seoTitle="How Christmas Is Celebrated in Ghana's Central Region",
  seoDescription="From Christmas Eve services to family feasts and festive street celebrations, here is how Christmas is celebrated in Ghana's Central Region.",
  related=["b54f99c0-6214-4e73-8794-7716d147ba5c", "8b48e11c-7638-4021-8ae7-01fc6aa70461"],
  body=[
   p("Christmas in Ghana is a whole season, not a single day. From mid-December, towns across the Central Region come alive with music, visitors, and preparations. If you are visiting Agona Swedru for the holidays, here is what to expect."),
   h2("Faith and Fellowship"),
   p("Church is at the heart of Christmas for many Ghanaian families. Carol services, Christmas Eve gatherings, and Christmas morning services draw large congregations, often with choirs, drumming, and dancing. If friends or family invite you along, dress smartly and arrive early, as churches fill up quickly."),
   h2("Food, Family, and New Clothes"),
   li("The Christmas meal: ", "jollof rice, fried rice, chicken, goat, and fufu with light soup are festive favourites, shared generously with neighbours and visitors."),
   li("New outfits: ", "children and adults alike often wear new clothes on Christmas Day, many sewn from colourful African prints."),
   li("Visiting: ", "Boxing Day (26 December) is a public holiday and a popular day for visiting relatives and friends."),
   img("hut", "Thatched Summer Hut at Royal Solwezi Lodge", "Take a break from the festivities in the shade of our Summer Hut"),
   h2("Street Celebrations"),
   p("Across the Central Region, the holidays bring street parties, music, and colourful masquerade (fancy dress) parades. Winneba is especially well known for its New Year masquerade tradition. Ask locals about events happening during your stay."),
   img("exterior", "Royal Solwezi Lodge building and grounds in Agona Swedru", "Return each evening to a calm, secure base in Agona Swedru"),
   p("Experience a Central Region Christmas with a comfortable room to come back to. " + CONTACT),
  ]),
 dict(
  _id="post-merry-christmas-from-royal-solwezi-lodge-2026",
  publishedAt="2026-12-24T01:00:00.000Z",
  title="Merry Christmas From All of Us at Royal Solwezi Lodge",
  slug="merry-christmas-from-royal-solwezi-lodge",
  cover=("lobby", "Reception lobby and spiral staircase at Royal Solwezi Lodge"),
  excerpt="A Christmas message from our team, plus what you need to know about staying, dining, and relaxing with us over the Christmas weekend.",
  categories=["Lodge News"],
  tags=["Merry Christmas", "Christmas 2026", "Lodge News", "Agona Swedru", "Festive Season"],
  seoTitle="Merry Christmas From Royal Solwezi Lodge, Agona Swedru",
  seoDescription="Season's greetings from Royal Solwezi Lodge in Agona Swedru. Our 24/7 front desk is here to help you enjoy a restful, joyful Christmas.",
  related=["post-christmas-homecoming-agona-swedru-2026", "post-family-christmas-gathering-agona-swedru-2026"],
  body=[
   p("Christmas Eve is here! From everyone at Royal Solwezi Lodge, thank you for spending part of your festive season with us. Whether you are home with family, travelling to see loved ones, or staying with us in Agona Swedru, we wish you a joyful and peaceful Christmas."),
   h2("Here for You Over Christmas"),
   p("Our reception stays open 24/7 through the holidays, so whether you arrive on Christmas Eve or need help on Boxing Day, someone is always on hand. Standby power, secure gated parking, and round-the-clock security keep things calm while the celebrations go on."),
   img("hut", "Summer Hut and courtyard at Royal Solwezi Lodge", "Unwind between family visits at our shaded Summer Hut"),
   h2("Make the Most of Your Stay"),
   li("Relax at the Summer Hut: ", "a shaded, breezy spot to unwind between family visits."),
   li("Kitchen & Bar: ", "Ghanaian dishes and cold drinks on site. Ask the front desk about serving times over the holidays."),
   li("Laundry & ironing: ", "keep your Christmas outfits fresh for church and family gatherings."),
   img("deluxe_bed", "Deluxe Room with king bed at Royal Solwezi Lodge", "A comfortable room to come back to after the celebrations"),
   p("Still looking for a room over Christmas or the New Year? " + CONTACT + " Merry Christmas, and see you soon!"),
  ]),
 dict(
  _id="post-restful-break-between-christmas-new-year-2026",
  publishedAt="2026-12-28T01:00:00.000Z",
  title="The Quiet Week: A Restful Break Between Christmas and New Year",
  slug="restful-break-between-christmas-and-new-year-agona-swedru",
  cover=("deluxe_lounge", "Deluxe Room lounge armchair at Royal Solwezi Lodge"),
  excerpt="After the Christmas rush and before the New Year celebrations, the days in between are perfect for slowing down. Ideas for a restful midweek stay in Agona Swedru.",
  categories=["Hospitality", "Travel Tips"],
  tags=["Midweek Stay", "Rest and Relaxation", "Holiday Break", "Summer Hut", "Agona Swedru"],
  seoTitle="A Restful Break Between Christmas & New Year | Royal Solwezi Lodge",
  seoDescription="Recharge between Christmas and New Year with a quiet midweek stay at Royal Solwezi Lodge in Agona Swedru: comfortable rooms, a Summer Hut, and good food.",
  related=["post-long-holiday-stay-agona-swedru-2026", "4adab76c-90f7-445c-8696-fec8e5c8eefa"],
  body=[
   p("Christmas can be wonderful and exhausting at the same time: early church services, back-to-back family visits, cooking, travelling, and hosting. The days between Christmas and the New Year are the perfect chance to catch your breath before the next round of celebrations."),
   h2("Ideas for a Restful Midweek Stay"),
   li("Sleep in: ", "check-out isn't until 12:00 PM, so you can enjoy a slow morning in an air-conditioned Executive or Deluxe Room."),
   li("Unplug at the Summer Hut: ", "bring a book, order a cold drink from the bar, and let the afternoon pass in the shade."),
   li("Eat well without cooking: ", "after days in the kitchen at home, let our kitchen serve you Ghanaian favourites."),
   li("Refresh your wardrobe: ", "use our laundry and ironing space so you are ready for New Year's Eve."),
   img("hut", "Thatched Summer Hut at Royal Solwezi Lodge", "Let the afternoon slip by in the shade of the Summer Hut"),
   h2("A Good Time to Plan Ahead"),
   p("Quieter days are also a good time to think about the year ahead. If you are planning a wedding, workshop, or family celebration in 2027, our team can show you the Event Center, Conference Room, and rooms while you are here."),
   img("exec", "Executive Room with queen bed at Royal Solwezi Lodge", "Settle into a calm, air-conditioned room and recharge"),
   p(CONTACT),
  ]),
 dict(
  _id="post-plan-2027-events-agona-swedru",
  publishedAt="2026-12-29T01:00:00.000Z",
  title="Planning a Wedding, Workshop, or Party in 2027? Book Your Venue Early",
  slug="plan-2027-events-venue-booking-agona-swedru",
  cover=("pavilion", "Open courtyard pavilion and grounds at Royal Solwezi Lodge"),
  excerpt="Popular dates fill up quickly. How to plan your 2027 event at Royal Solwezi Lodge, from choosing the right space to booking rooms for your guests.",
  categories=["Events"],
  tags=["2027 Events", "Wedding Venue", "Workshop Venue", "Event Planning", "Agona Swedru"],
  seoTitle="Plan Your 2027 Event in Agona Swedru | Royal Solwezi Lodge",
  seoDescription="Book early for 2027: weddings, birthdays, workshops, and seminars at Royal Solwezi Lodge's Event Center and 30–40 seat Conference Room in Agona Swedru.",
  related=["b4708c6d-359d-41ea-ac29-ffccbef08530", "071cc88c-217c-4974-8a01-2329f2dc7d70"],
  body=[
   p("A new year brings new milestones: weddings, engagements, birthdays, anniversaries, training workshops, and church or community programmes. If you have an event in mind for 2027, the earlier you plan, the more choice you have over dates and arrangements."),
   h2("Choose the Right Space"),
   li("Event Center: ", "a flexible open-air space for weddings, birthdays, anniversaries, and receptions."),
   li("Conference Room: ", "seats 30 to 40 people, with a presentation screen and projection facilities for workshops, seminars, and meetings."),
   li("Summer Hut: ", "a shaded spot for smaller gatherings, cocktail hours, or breakout conversations."),
   img("conference", "Conference Room with presentation screen at Royal Solwezi Lodge", "Our Conference Room seats 30 to 40 for workshops and seminars"),
   h2("A Simple Planning Timeline"),
   li("Three to six months ahead: ", "confirm your date, expected guest numbers, and preferred space with our team."),
   li("One to two months ahead: ", "agree on food and drinks from our kitchen and licensed bar, and reserve rooms for out-of-town guests."),
   li("The final week: ", "confirm final numbers, arrival times, and any setup needs."),
   h2("Everything in One Place"),
   p("With 17 guest rooms, free secure parking, standby power, and 24/7 security, your guests can celebrate, rest, and travel home without worry."),
   img("entrance", "Front entrance of Royal Solwezi Lodge", "Easy to find near the Ekwamkrom Police Barrier in Agona Swedru"),
   p("Ready to talk dates? " + CONTACT),
  ]),
 dict(
  _id="post-new-years-eve-watch-night-agona-swedru-2026",
  publishedAt="2026-12-30T01:00:00.000Z",
  title="New Year's Eve in Agona Swedru: Watch-Night Services and a Safe Place to Rest",
  slug="new-years-eve-watch-night-agona-swedru",
  cover=("exterior", "Royal Solwezi Lodge guest building in Agona Swedru"),
  excerpt="Crossing over into 2027 in Agona Swedru? Tips for watch-night services, celebrating safely, and why staying nearby beats a late-night drive home.",
  categories=["Agona Swedru", "Travel Tips"],
  tags=["New Year's Eve", "Watch Night", "Crossover Service", "Travel Safety", "Agona Swedru"],
  seoTitle="New Year's Eve in Agona Swedru | Royal Solwezi Lodge",
  seoDescription="Celebrating New Year's Eve in Agona Swedru? Plan for watch-night services, celebrate safely, and stay nearby at Royal Solwezi Lodge instead of driving late.",
  related=["post-christmas-traditions-central-region-ghana-2026", "post-festive-road-trip-accra-agona-swedru-2026"],
  body=[
   p("In Ghana, New Year's Eve is often spent in church. Watch-night or crossover services run late into the night with praise, prayer, and thanksgiving before the countdown to midnight. Others mark the moment with family, friends, music, and fireworks."),
   h2("Tips for a Smooth New Year's Eve"),
   li("Plan your timing: ", "crossover services often begin in the evening and run past midnight. Find out the start time in advance and arrive early for a seat."),
   li("Dress comfortably: ", "it can be a long night, so wear comfortable shoes and light clothing."),
   li("Keep valuables secure: ", "crowded venues and busy roads call for extra care with phones and bags."),
   img("lobby", "Reception lobby at Royal Solwezi Lodge", "Our 24/7 reception welcomes you back, whatever time the celebrations end"),
   h2("Don't Drive Home Tired"),
   p("Roads are busy and many drivers are tired in the early hours of New Year's Day. Rather than making a long drive after the service, book a room nearby and travel home rested in daylight. Our reception is open 24/7, so arriving back at 1:00 or 2:00 AM is no problem."),
   h2("Start 2027 Rested"),
   p("With check-out at 12:00 PM, you can sleep in on New Year's morning before heading out to visit family. Secure gated parking and 24/7 security mean your car is safe while you celebrate."),
   img("deluxe_bed", "Deluxe Room with king bed at Royal Solwezi Lodge", "Sleep in on New Year's morning in a comfortable Deluxe Room"),
   p("Book your New Year's Eve room early. " + CONTACT),
  ]),
 dict(
  _id="post-thank-you-2026-royal-solwezi-lodge",
  publishedAt="2026-12-31T01:00:00.000Z",
  title="Thank You for 2026: A Year-End Note From Royal Solwezi Lodge",
  slug="thank-you-2026-year-end-note-royal-solwezi-lodge",
  cover=("entrance", "Front entrance and garden at Royal Solwezi Lodge, Agona Swedru"),
  excerpt="As 2026 comes to a close, a heartfelt thank you to every guest, event host, and neighbour who made this year special, and what we are carrying into 2027.",
  categories=["Lodge News"],
  tags=["Thank You", "Year in Review", "2026", "Lodge News", "Agona Swedru"],
  seoTitle="Thank You for 2026 | Royal Solwezi Lodge, Agona Swedru",
  seoDescription="A year-end thank you from Royal Solwezi Lodge in Agona Swedru to our guests, event hosts, and community, and what we are carrying into 2027.",
  related=["497fdcb2-70ed-472a-aea2-363299ea07fd", "a74574d7-fce4-49f2-a754-3f2fb9f8e07f"],
  body=[
   p("As the last day of 2026 arrives, we want to say a simple but heartfelt thank you. To every guest who stayed with us, every family that celebrated in our Event Center, every team that met in our Conference Room, and every neighbour who stopped by for a meal or a drink: you made this year special."),
   h2("What This Year Meant to Us"),
   p("Hospitality is about people. This year we welcomed business travellers, families coming home, wedding guests, and weekend visitors from Accra and beyond. Every stay taught us something about making Royal Solwezi Lodge more comfortable and welcoming."),
   img("lobby", "Grand reception lobby at Royal Solwezi Lodge", "Thank you for walking through our doors in 2026"),
   h2("Easier Ways to Reach Us"),
   p("This year we launched our new website and blog, along with direct WhatsApp booking, so you can check availability, reserve a room, and get answers from our front desk in minutes, without third-party booking fees."),
   h2("What We're Carrying Into 2027"),
   li("Comfort: ", "clean, well-kept Executive, Deluxe, and Standard rooms with daily housekeeping."),
   li("Reliability: ", "standby power, secure gated parking, and 24/7 security."),
   li("Warm service: ", "a 24/7 front desk that is always a message away."),
   img("hut", "Summer Hut and courtyard at Royal Solwezi Lodge", "Here's to more good moments together in 2027"),
   p("From all of us at Royal Solwezi Lodge, thank you, and Happy New Year in advance! " + CONTACT),
  ]),
 dict(
  _id="post-happy-new-year-2027-return-journey-tips",
  publishedAt="2027-01-01T01:00:00.000Z",
  title="Happy New Year 2027! Tips for a Smooth Journey Home After the Holidays",
  slug="happy-new-year-2027-return-journey-tips",
  cover=("exterior", "Royal Solwezi Lodge building and grounds in Agona Swedru"),
  excerpt="Happy New Year from Royal Solwezi Lodge! Before you head back to Accra or beyond, here are practical tips for beating the post-holiday traffic and travelling safely.",
  categories=["Lodge News", "Travel Tips"],
  tags=["Happy New Year", "2027", "Return Journey", "Holiday Traffic", "Travel Safety"],
  seoTitle="Happy New Year 2027 & Return Travel Tips | Royal Solwezi Lodge",
  seoDescription="Happy New Year from Royal Solwezi Lodge! Tips for avoiding post-holiday traffic and travelling safely from Agona Swedru back to Accra and beyond.",
  related=["post-new-years-eve-watch-night-agona-swedru-2026", "post-festive-road-trip-accra-agona-swedru-2026"],
  body=[
   p("Happy New Year from all of us at Royal Solwezi Lodge! We hope 2027 brings you good health, success, and plenty of reasons to celebrate. As the holiday season winds down, many of our guests will soon make the journey back to Accra, Kumasi, and beyond."),
   h2("Beat the Post-Holiday Rush"),
   li("Avoid the busiest days: ", "the first weekend of January is usually the peak for return trips. If you can, travel a day earlier or later."),
   li("Leave early in the morning: ", "an early start helps you clear busy stretches, such as the approach to Kasoa, before traffic builds."),
   li("Check your vehicle again: ", "after a long holiday, check tyres, oil, and coolant before the drive home."),
   img("entrance", "Front entrance of Royal Solwezi Lodge", "Safe travels, and thank you for staying with us"),
   h2("Make Your Last Day Count"),
   p("Check-out is by 12:00 PM. If you need a little more time, ask our front desk about late check-out, subject to availability. Or extend your stay by one more restful night and travel home fresh the next morning."),
   h2("Already Planning Your Next Visit?"),
   p("Whether it is a weekend getaway, a business trip, a family visit, or an event, we look forward to welcoming you back in 2027."),
   img("deluxe_lounge", "Deluxe Room lounge corner at Royal Solwezi Lodge", "Your room will be ready whenever you return"),
   p(CONTACT + " Happy New Year!"),
  ]),
]

docs = []
for x in posts:
    docs.append({
        "_id": x["_id"], "_type": "post", "title": x["title"],
        "slug": {"_type": "slug", "current": x["slug"]},
        "coverImage": {"_type": "image", "alt": x["cover"][1], "asset": {"_type": "reference", "_ref": IMG[x["cover"][0]]}},
        "excerpt": x["excerpt"], "body": x["body"], "author": "Royal Solwezi Lodge",
        "publishedAt": x["publishedAt"], "categories": x["categories"], "featured": False,
        "tags": x["tags"], "relatedPosts": [ref(r) for r in x["related"]],
        "seoTitle": x["seoTitle"], "seoDescription": x["seoDescription"],
    })
    assert 10 <= len(x["title"]) <= 100 and len(x["excerpt"]) <= 200 and len(x["seoTitle"]) <= 70 and len(x["seoDescription"]) <= 160, x["title"]

# --since=YYYY-MM-DD: only send posts publishing on or after that date (leave older posts untouched)
since = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--since=")), None)
if since:
    docs = [d for d in docs if d["publishedAt"][:10] >= since]

payload = {"mutations": [{"createOrReplace": d} for d in docs]}

if "--publish" not in sys.argv:
    json.dump(payload, sys.stdout, indent=2)
    sys.exit(0)

env_file = Path(__file__).resolve().parent.parent / ".env.local"
if env_file.exists():
    for line in env_file.read_text().splitlines():
        if "=" in line and not line.lstrip().startswith("#"):
            key, val = line.split("=", 1)
            os.environ.setdefault(key.strip(), val.strip())

project = os.environ["NEXT_PUBLIC_SANITY_PROJECT_ID"]
dataset = os.environ.get("NEXT_PUBLIC_SANITY_DATASET", "production")
token = os.environ["SANITY_API_WRITE_TOKEN"]
req = urllib.request.Request(
    f"https://{project}.api.sanity.io/v2024-01-01/data/mutate/{dataset}?returnIds=true",
    data=json.dumps(payload).encode(),
    headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
    method="POST",
)
with urllib.request.urlopen(req) as resp:
    result = json.load(resp)
for r, d in zip(result["results"], docs):
    print(f'{r["operation"]:8} {d["publishedAt"]}  {d["title"]}')
