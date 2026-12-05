import { business, siteUrl } from "@/data/business";
import { media } from "@/data/media";
import { rooms } from "@/data/rooms";

export default function JsonLd() {
  const l = business.location;
  const fullHeroUrl = `${siteUrl}${media.hero}`;
  const fullLogoUrl = `${siteUrl}/logo.jpg`;

  // Converts "1:00 PM" style times from business.ts into schema.org "13:00:00".
  const toIsoTime = (t: string) => {
    const m = t.match(/^(\d{1,2}):(\d{2})\s*(AM|PM)$/i);
    if (!m) return undefined;
    let h = Number(m[1]) % 12;
    if (m[3].toUpperCase() === "PM") h += 12;
    return `${String(h).padStart(2, "0")}:${m[2]}:00`;
  };

  const sameAs = [business.social.facebook, business.social.instagram].filter(Boolean);

  // 1. Primary LodgingBusiness Schema.
  // Every value below comes from facts already published on the site
  // (business.ts, rooms.ts, the FAQ and amenities copy). Unconfirmed facts are
  // only added once they are set in business.ts.
  const lodgingBusiness: Record<string, unknown> = {
    "@context": "https://schema.org",
    "@type": "LodgingBusiness",
    "@id": `${siteUrl}/#lodging`,
    name: business.name,
    url: siteUrl,
    logo: fullLogoUrl,
    image: [
      fullHeroUrl,
      `${siteUrl}/images/exterior/exterior-2.jpeg`,
      `${siteUrl}/images/interior/lobby-stairs.jpeg`,
      `${siteUrl}/images/rooms/executive-1.jpeg`,
    ],
    description:
      "Royal Solwezi Lodge offers 17 comfortable guest rooms (Executive and Deluxe with air conditioning, Standard with ceiling fans), a kitchen and bar, an outdoor summer hut, a conference room, and an event center in Agona Swedru, Central Region, Ghana.",
    telephone: business.phone,
    email: business.email,
    numberOfRooms: business.roomCount,
    currenciesAccepted: "GHS",
    // As stated in the site FAQ.
    paymentAccepted: "Cash, Mobile Money (MTN Mobile Money, Telecel Cash), Bank Transfer",
    address: {
      "@type": "PostalAddress",
      streetAddress: l.street,
      addressLocality: l.city,
      addressRegion: l.region,
      addressCountry: l.countryCode,
    },
    hasMap: business.googleMapsUrl,
    contactPoint: [
      {
        "@type": "ContactPoint",
        telephone: business.phone,
        contactType: "reservations",
        availableLanguage: ["English"],
      },
      {
        "@type": "ContactPoint",
        telephone: business.altPhone,
        contactType: "customer service",
        availableLanguage: ["English"],
      },
    ],
    checkinTime: toIsoTime(business.checkIn),
    checkoutTime: toIsoTime(business.checkOut),
    // Reception is listed as "Open 24/7".
    openingHoursSpecification: [
      {
        "@type": "OpeningHoursSpecification",
        dayOfWeek: [
          "Monday",
          "Tuesday",
          "Wednesday",
          "Thursday",
          "Friday",
          "Saturday",
          "Sunday",
        ],
        opens: "00:00",
        closes: "23:59",
      },
    ],
    amenityFeature: [
      "Air Conditioning (Executive & Deluxe rooms)",
      "Kitchen & Bar",
      "Conference Room (30-40 people)",
      "Event Center",
      "Summer Hut Relaxation Area",
      "Laundry & Ironing Services",
      "Free Gated Parking",
      "24/7 Security",
      "Standby Power Generator",
    ].map((name) => ({ "@type": "LocationFeatureSpecification", name, value: true })),
    containsPlace: rooms.map((r) => ({
      "@type": "HotelRoom",
      name: r.title,
      description: r.description,
      bed: {
        "@type": "BedDetails",
        numberOfBeds: 1,
        typeOfBed: r.specs.bedType,
      },
      occupancy: {
        "@type": "QuantitativeValue",
        maxValue: r.specs.maxGuests,
      },
    })),
  };

  if (sameAs.length) lodgingBusiness.sameAs = sameAs;
  if (business.priceRange) lodgingBusiness.priceRange = business.priceRange;
  if (business.geo) {
    lodgingBusiness.geo = {
      "@type": "GeoCoordinates",
      latitude: business.geo.latitude,
      longitude: business.geo.longitude,
    };
  }

  if (business.rating) {
    lodgingBusiness.aggregateRating = {
      "@type": "AggregateRating",
      ratingValue: business.rating.value,
      reviewCount: business.rating.count,
    };
  }

  // 2. WebSite Schema
  const websiteSchema = {
    "@context": "https://schema.org",
    "@type": "WebSite",
    "@id": `${siteUrl}/#website`,
    name: business.name,
    url: siteUrl,
    publisher: {
      "@id": `${siteUrl}/#lodging`,
    },
  };

  return (
    <script
      type="application/ld+json"
      dangerouslySetInnerHTML={{
        __html: JSON.stringify([lodgingBusiness, websiteSchema]),
      }}
    />
  );
}
