import Link from 'next/link'
import Image from 'next/image'
import { urlFor } from '@/sanity/image'
import { CalendarDays } from 'lucide-react'

type RelatedPost = {
  _id: string
  title: string
  slug: { current: string }
  excerpt?: string
  coverImage?: { asset: { _ref: string }; alt?: string }
  publishedAt?: string
  categories?: string[]
}

export default function RelatedPosts({ posts: rawPosts }: { posts: (RelatedPost | null)[] }) {
  // A related-post reference can point at a deleted, draft-only or unpublished post,
  // which Sanity returns as null. Skip those instead of crashing the page build.
  const posts = (rawPosts ?? []).filter((p): p is RelatedPost => Boolean(p?.slug?.current))
  if (posts.length === 0) return null

  return (
    <section className="mt-14 border-t border-line pt-10">
      <h2 className="mb-6 font-serif text-2xl font-bold text-forest-dark">
        You Might Also Enjoy
      </h2>
      <div className="grid grid-cols-1 gap-5 sm:grid-cols-3">
        {posts.map((post) => {
          const coverUrl = post.coverImage?.asset?._ref
            ? urlFor(post.coverImage).width(600).height(360).fit('crop').auto('format').url()
            : null
          const date = post.publishedAt
            ? new Date(post.publishedAt).toLocaleDateString('en-GB', {
                day: 'numeric',
                month: 'short',
                year: 'numeric',
              })
            : null

          return (
            <Link
              key={post._id}
              href={`/blog/${post.slug.current}`}
              className="card group overflow-hidden transition-all duration-300 hover:border-gold/40 hover:shadow-md"
            >
              <div className="relative h-36 bg-tint">
                {coverUrl ? (
                  <Image
                    src={coverUrl}
                    alt={post.coverImage?.alt || post.title}
                    fill
                    className="object-cover transition-transform duration-500 group-hover:scale-105"
                    sizes="(max-width: 640px) 100vw, 33vw"
                  />
                ) : (
                  <div className="flex h-full w-full items-center justify-center bg-gradient-to-br from-tint to-line">
                    <span className="text-3xl text-forest/30">🏨</span>
                  </div>
                )}
              </div>
              <div className="p-4">
                <p className="line-clamp-2 font-serif text-sm font-semibold leading-snug text-forest transition-colors group-hover:text-gold-deep">
                  {post.title}
                </p>
                {date && (
                  <p className="mt-2 flex items-center gap-1 text-xs text-ink/50">
                    <CalendarDays size={11} className="text-gold-deep" />
                    {date}
                  </p>
                )}
              </div>
            </Link>
          )
        })}
      </div>
    </section>
  )
}
