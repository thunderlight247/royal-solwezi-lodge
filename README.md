# Royal Solwezi Lodge

Website for **Royal Solwezi Lodge**, a 17-room lodge near the Ekwamkrom Police Barrier in Agona Swedru, Central Region, Ghana.
Live at [www.royalsolwezilodge.com](https://www.royalsolwezilodge.com).

Built with Next.js 15 (App Router), React 19, Tailwind CSS 3 and Framer Motion. The blog is powered by Sanity, with the editor at `/studio`.

## Run it locally

You need Node.js 20 or newer (22 recommended).

```bash
npm install
cp .env.example .env.local   # optional, every value has a default
npm run dev                  # http://localhost:3000
```

Other scripts:

| Command         | What it does                         |
| --------------- | ------------------------------------ |
| `npm run build` | Production build (type check + lint) |
| `npm run start` | Serve the production build           |

The site builds and runs without any environment variables. Without `NEXT_PUBLIC_SANITY_PROJECT_ID`, the blog shows a "Coming Soon" state and `/studio` cannot connect.

## Where things live

| Path                     | Contents                                                       |
| ------------------------ | -------------------------------------------------------------- |
| `src/data/business.ts`   | Name, address, phones, email, check-in/out times, nav links     |
| `src/data/rooms.ts`      | Room categories, specs and photos                               |
| `src/data/*.ts`          | Amenities, services, gallery, menu, testimonials                |
| `public/images/`         | Lodge photography (exterior, rooms, interior, facilities)       |
| `src/app/globals.css`    | Global styles and shared classes (`.btn`, `.card`, `.field`)    |
| `tailwind.config.ts`     | Brand colours: forest green, gold, cream                        |
| `src/sanity/`            | Sanity client and blog post schema                              |

Bookings are sent to the front desk on WhatsApp (`src/lib/whatsapp.ts`); there is no payment backend.

## Deploy

Deploy to Vercel and set the variables from `.env.example` in the project settings.

## Open items to confirm with the client

- Google rating and review count (`business.rating` stays hidden until verified)
- Room prices, breakfast, and final check-in/out times
- Exact Google Maps pin
- Preferred public name: the reception poster and email say "Solwezy Guest House"
