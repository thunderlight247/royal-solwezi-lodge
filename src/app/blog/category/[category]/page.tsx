import { notFound } from 'next/navigation'
import Link from 'next/link'
import { getPostsByCategory, getAllCategorySlugs } from '@/lib/queries'
import { pageMeta } from '@/lib/metadata'
import PostCard from '@/components/blog/PostCard'
import { PageHero } from '@/components/Section'
import { ArrowLeft } from 'lucide-react'
import type { Metadata } from 'next'

type Props = {
  params: Promise<{ category: string }>
}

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

export async function generateStaticParams() {
  try {
    return await getAllCategorySlugs()
  } catch {
    return []
  }
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { category } = await params
  const label = decodeURIComponent(category)
  return pageMeta(
    `${label} — Blog`,
    `Browse all Royal Solwezi Lodge blog posts about ${label}. Stories, travel tips and news from Agona Swedru, Central Region Ghana.`,
    `/blog/category/${category}`,
    { keywords: [label, 'Royal Solwezi Lodge', 'Agona Swedru'] }
  )
}

export const revalidate = 60

export default async function CategoryPage({ params }: Props) {
  const { category } = await params
  const label = decodeURIComponent(category)
  let posts: Post[] = []

  try {
    posts = await getPostsByCategory(label)
  } catch {
    // Sanity not configured
  }

  if (posts.length === 0) notFound()

  return (
    <div className="bg-cream">
      <PageHero
        tag="Category"
        title={label}
        intro={`${posts.length} ${posts.length === 1 ? 'article' : 'articles'} published under ${label}`}
      />

      <section className="mx-auto max-w-6xl px-4 py-12 md:py-16">
        <Link
          href="/blog"
          className="mb-8 inline-flex items-center gap-2 text-sm font-medium text-forest transition-colors hover:text-gold-deep"
        >
          <ArrowLeft size={15} />
          All Posts
        </Link>

        <div className="grid grid-cols-1 gap-8 sm:grid-cols-2 lg:grid-cols-3">
          {posts.map((post: Post) => (
            <PostCard key={post._id} post={post} />
          ))}
        </div>
      </section>
    </div>
  )
}
