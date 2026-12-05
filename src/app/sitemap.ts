import type { MetadataRoute } from "next";
import { siteUrl } from "@/data/business";
import { getAllCategories, getPostsForSitemap } from "@/lib/queries";

// Rebuild the sitemap hourly so new blog posts show up without a redeploy.
export const revalidate = 3600;

export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  const now = new Date();

  // /menu is left out on purpose: it is hidden from the navigation until the
  // client supplies the final dishes and photos. Add it back when it goes live.
  const routes = [
    { path: "", changeFrequency: "weekly" as const, priority: 1.0 },
    { path: "/rooms", changeFrequency: "weekly" as const, priority: 0.9 },
    { path: "/book", changeFrequency: "monthly" as const, priority: 0.8 },
    { path: "/amenities", changeFrequency: "monthly" as const, priority: 0.8 },
    { path: "/gallery", changeFrequency: "monthly" as const, priority: 0.8 },
    { path: "/about", changeFrequency: "monthly" as const, priority: 0.7 },
    { path: "/location", changeFrequency: "monthly" as const, priority: 0.7 },
    { path: "/contact", changeFrequency: "monthly" as const, priority: 0.7 },
    { path: "/blog", changeFrequency: "weekly" as const, priority: 0.7 },
  ];

  const staticEntries: MetadataRoute.Sitemap = routes.map((r) => ({
    url: `${siteUrl}${r.path}`,
    lastModified: now,
    changeFrequency: r.changeFrequency,
    priority: r.priority,
  }));

  // Blog entries come from Sanity. If Sanity is unreachable or not configured,
  // still serve the static pages rather than failing the whole sitemap.
  let postEntries: MetadataRoute.Sitemap = [];
  let categoryEntries: MetadataRoute.Sitemap = [];
  try {
    const [posts, categories] = await Promise.all([getPostsForSitemap(), getAllCategories()]);
    postEntries = posts.map((p) => ({
      url: `${siteUrl}/blog/${p.slug}`,
      lastModified: p.updatedAt ? new Date(p.updatedAt) : now,
      changeFrequency: "monthly" as const,
      priority: 0.6,
    }));
    categoryEntries = categories.map((c) => ({
      url: `${siteUrl}/blog/category/${encodeURIComponent(c)}`,
      lastModified: now,
      changeFrequency: "weekly" as const,
      priority: 0.4,
    }));
  } catch {
    // Sanity unavailable: static routes only.
  }

  return [...staticEntries, ...postEntries, ...categoryEntries];
}
