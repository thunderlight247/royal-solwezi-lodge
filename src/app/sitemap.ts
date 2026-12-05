import type { MetadataRoute } from "next";
import { siteUrl } from "@/data/business";
import { getAllPosts, getAllCategories } from "@/lib/queries";

export const revalidate = 60;

export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  const now = new Date();

  const staticRoutes: MetadataRoute.Sitemap = [
    { path: "", changeFrequency: "weekly" as const, priority: 1.0 },
    { path: "/rooms", changeFrequency: "weekly" as const, priority: 0.9 },
    { path: "/blog", changeFrequency: "daily" as const, priority: 0.85 },
    { path: "/book", changeFrequency: "monthly" as const, priority: 0.8 },
    { path: "/amenities", changeFrequency: "monthly" as const, priority: 0.8 },
    { path: "/gallery", changeFrequency: "monthly" as const, priority: 0.8 },
    { path: "/about", changeFrequency: "monthly" as const, priority: 0.7 },
    { path: "/location", changeFrequency: "monthly" as const, priority: 0.7 },
    { path: "/contact", changeFrequency: "monthly" as const, priority: 0.7 },
  ].map((r) => ({
    url: `${siteUrl}${r.path}`,
    lastModified: now,
    changeFrequency: r.changeFrequency,
    priority: r.priority,
  }));

  let blogEntries: MetadataRoute.Sitemap = [];
  let categoryEntries: MetadataRoute.Sitemap = [];

  try {
    const [posts, categories] = await Promise.all([getAllPosts(), getAllCategories()]);

    blogEntries = (posts as Array<{ slug?: { current?: string }; publishedAt?: string }>)
      .filter((p) => p?.slug?.current)
      .map((p) => ({
        url: `${siteUrl}/blog/${p.slug!.current}`,
        lastModified: p.publishedAt ? new Date(p.publishedAt) : now,
        changeFrequency: "monthly" as const,
        priority: 0.7,
      }));

    categoryEntries = categories.map((cat) => ({
      url: `${siteUrl}/blog/category/${encodeURIComponent(cat)}`,
      lastModified: now,
      changeFrequency: "weekly" as const,
      priority: 0.6,
    }));
  } catch {
    // Gracefully fall back to static routes if Sanity is unreachable
  }

  return [...staticRoutes, ...blogEntries, ...categoryEntries];
}
