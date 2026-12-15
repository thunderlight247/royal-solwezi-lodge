"""Create (or schedule) blog posts in Sanity.

Edit the `posts` list below, then:
  python3 scripts/sanity-posts.py            # dry run: print the mutation JSON
  python3 scripts/sanity-posts.py --publish  # send to Sanity (production dataset)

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
