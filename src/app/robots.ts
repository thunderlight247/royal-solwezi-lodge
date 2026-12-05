import type { MetadataRoute } from "next";
import { siteUrl } from "@/data/business";

export default function robots(): MetadataRoute.Robots {
  return {
    rules: {
      userAgent: "*",
      allow: "/",
      // The Sanity Studio is the content editor, not a page for guests.
      disallow: ["/studio"],
    },
    sitemap: `${siteUrl}/sitemap.xml`,
    host: siteUrl,
  };
}
