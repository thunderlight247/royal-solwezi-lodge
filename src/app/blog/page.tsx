import { getAllPosts, getAllCategories } from '@/lib/queries'
import { pageMeta } from '@/lib/metadata'
import PostCard from '@/components/blog/PostCard'
import { PageHero } from '@/components/Section'
import { Tag } from 'lucide-react'
import Link from 'next/link'

type Post = {
  _id: string
  title: string
  slug: { current: string }
  excerpt?: string
  coverImage?: { asset: { _ref: string }; alt?: string }
  author?: string
  publishedAt?: string
  categories?: string[]
  featured?: boolean
}

export const metadata = pageMeta(
  'Blog',
  'Stay up to date with the latest news, travel tips, and stories from Royal Solwezi Lodge in Agona Swedru, Central Region Ghana.',
  '/blog',
  {
    keywords: [
      'Royal Solwezi Lodge blog',
      'Agona Swedru travel tips',
      'Ghana lodge news',
      'Central Region Ghana tourism',
    ],
  }
)

export const revalidate = 60

export default async function BlogPage() {
  let posts: Post[] = []
  let categories: string[] = []

  try {
    ;[posts, categories] = await Promise.all([getAllPosts(), getAllCategories()])
  } catch {
    // Sanity not configured yet — show empty state
  }

  return (
    <div className="bg-cream">
      <PageHero
        tag="Stories & Local Guides"
        title="Royal Solwezi Journal"
        intro="Travel guides, hospitality updates, and stories from Royal Solwezi Lodge — your peaceful home in Agona Swedru."
      />

      {/* Category Filter */}
      {categories.length > 0 && (
        <section className="sticky top-[61px] z-20 border-b border-line bg-cream/95 backdrop-blur-sm">
          <div className="mx-auto flex max-w-6xl items-center gap-2 overflow-x-auto px-4 py-3">
            <Link
              href="/blog"
              className="inline-flex flex-shrink-0 items-center gap-1.5 rounded-full bg-forest px-4 py-1.5 text-sm font-medium text-white shadow-sm"
            >
              All
            </Link>
            {categories.map((cat) => (
              <Link
                key={cat}
                href={`/blog/category/${encodeURIComponent(cat)}`}
                className="inline-flex flex-shrink-0 items-center gap-1.5 rounded-full border border-line bg-white px-4 py-1.5 text-sm font-medium text-forest transition-colors hover:border-gold/50 hover:bg-tint"
              >
                <Tag size={11} className="text-gold-deep" />
                {cat}
              </Link>
            ))}
          </div>
        </section>
      )}

      {/* Posts Grid */}
      <section className="mx-auto max-w-6xl px-4 py-14 md:py-16">
        {posts.length === 0 ? (
          <div className="card mx-auto max-w-md px-6 py-16 text-center">
            <div className="mb-4 text-5xl">✍️</div>
            <h2 className="mb-2 font-serif text-2xl font-semibold text-forest">
              Coming Soon
            </h2>
            <p className="text-sm leading-relaxed text-ink/70">
              We&apos;re working on new articles. Check back soon for stories and travel tips from our lodge in Agona Swedru.
            </p>
          </div>
        ) : (
          <div className="grid grid-cols-1 gap-8 sm:grid-cols-2 lg:grid-cols-3">
            {posts.map((post: Post) => (
              <PostCard key={post._id} post={post} />
            ))}
          </div>
        )}
      </section>
    </div>
  )
}
