import Link from 'next/link'
import Image from 'next/image'
import { urlFor } from '@/sanity/image'
import { CalendarDays, User, Tag } from 'lucide-react'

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

export default function PostCard({ post }: { post: Post }) {
  const coverUrl = post.coverImage?.asset?._ref
    ? urlFor(post.coverImage).width(800).height(500).fit('crop').auto('format').url()
    : null

  const formattedDate = post.publishedAt
    ? new Date(post.publishedAt).toLocaleDateString('en-GB', {
        day: 'numeric',
        month: 'long',
        year: 'numeric',
      })
    : null

  return (
    <article className="card group overflow-hidden transition-all duration-300 hover:border-gold/40 hover:shadow-lg">
      <Link href={`/blog/${post.slug.current}`} className="flex h-full flex-col">
        {/* Cover Image */}
        <div className="relative h-52 overflow-hidden bg-tint">
          {coverUrl ? (
            <Image
              src={coverUrl}
              alt={post.coverImage?.alt || post.title}
              fill
              className="object-cover transition-transform duration-500 group-hover:scale-105"
              sizes="(max-width: 640px) 100vw, (max-width: 1024px) 50vw, 33vw"
            />
          ) : (
            <div className="flex h-full w-full items-center justify-center bg-gradient-to-br from-tint to-line">
              <span className="text-4xl text-forest/30">🏨</span>
            </div>
          )}
          {post.featured && (
            <span className="absolute top-3 left-3 rounded-full bg-gold px-3 py-1 text-xs font-semibold text-forest-dark shadow-sm">
              Featured
            </span>
          )}
        </div>

        {/* Content */}
        <div className="flex flex-1 flex-col p-5">
          {/* Categories */}
          {post.categories && post.categories.length > 0 && (
            <div className="mb-3 flex flex-wrap gap-2">
              {post.categories.slice(0, 2).map((cat) => (
                <span
                  key={cat}
                  className="inline-flex items-center gap-1 rounded-full bg-tint px-2.5 py-0.5 text-xs font-medium text-gold-deep"
                >
                  <Tag size={10} />
                  {cat}
                </span>
              ))}
            </div>
          )}

          {/* Title */}
          <h2 className="mb-2 line-clamp-2 font-serif text-xl font-semibold leading-snug text-forest transition-colors group-hover:text-gold-deep">
            {post.title}
          </h2>

          {/* Excerpt */}
          {post.excerpt && (
            <p className="mb-4 line-clamp-2 text-sm leading-relaxed text-ink/70">
              {post.excerpt}
            </p>
          )}

          {/* Meta */}
          <div className="mt-auto flex flex-wrap items-center gap-4 border-t border-line pt-3 text-xs text-ink/50">
            {post.author && (
              <span className="flex items-center gap-1">
                <User size={12} className="text-gold-deep" />
                {post.author}
              </span>
            )}
            {formattedDate && (
              <span className="flex items-center gap-1">
                <CalendarDays size={12} className="text-gold-deep" />
                {formattedDate}
              </span>
            )}
          </div>
        </div>
      </Link>
    </article>
  )
}
