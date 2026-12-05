import { notFound } from 'next/navigation'
import Image from 'next/image'
import Link from 'next/link'
import { PortableText } from '@portabletext/react'
import { getPostBySlug, getAllPostSlugs } from '@/lib/queries'
import {
  normalizePortableText,
  portableTextComponents,
} from '@/components/blog/PortableTextComponents'
import RelatedPosts from '@/components/blog/RelatedPosts'
import { urlFor } from '@/sanity/image'
import { business, siteUrl } from '@/data/business'
import { media } from '@/data/media'
import type { Metadata } from 'next'
import { CalendarDays, User, ArrowLeft, Tag } from 'lucide-react'

type Props = {
  params: Promise<{ slug: string }>
}

export async function generateStaticParams() {
  try {
    const slugs = await getAllPostSlugs()
    return slugs.map((s: { slug: string }) => ({ slug: s.slug }))
  } catch {
    return []
  }
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug } = await params
  let post: Awaited<ReturnType<typeof getPostBySlug>> = null

  try {
    post = await getPostBySlug(slug)
  } catch {
    // ignore
  }

  if (!post) {
    return { title: 'Post Not Found', robots: { index: false } }
  }

  const title = post.seoTitle || post.title
  const description =
    post.seoDescription || post.excerpt || `Read ${post.title} on the Royal Solwezi Lodge blog.`
  const hasCover = Boolean(post.coverImage?.asset?._ref)
  const coverUrl = hasCover
    ? urlFor(post.coverImage).width(1200).height(630).fit('crop').auto('format').url()
    : `${siteUrl}${media.hero}`
  const coverSize = hasCover ? { width: 1200, height: 630 } : media.heroSize

  return {
    // `absolute` stops the root layout template from repeating the brand name.
    title: { absolute: `${title} | ${business.name}` },
    description,
    alternates: { canonical: `${siteUrl}/blog/${slug}` },
    openGraph: {
      title,
      description,
      url: `${siteUrl}/blog/${slug}`,
      siteName: business.name,
      type: 'article',
      publishedTime: post.publishedAt,
      authors: [post.author || business.name],
      images: [{ url: coverUrl, ...coverSize, alt: post.title }],
    },
    twitter: {
      card: 'summary_large_image',
      title,
      description,
      images: [coverUrl],
    },
  }
}

export const revalidate = 60

export default async function BlogPostPage({ params }: Props) {
  const { slug } = await params
  let post: Awaited<ReturnType<typeof getPostBySlug>> = null

  try {
    post = await getPostBySlug(slug)
  } catch {
    // Sanity not configured
  }

  if (!post) notFound()

  const coverUrl = post.coverImage?.asset?._ref
    ? urlFor(post.coverImage).width(1400).height(760).fit('crop').auto('format').url()
    : null

  const formattedDate = post.publishedAt
    ? new Date(post.publishedAt).toLocaleDateString('en-GB', {
        day: 'numeric',
        month: 'long',
        year: 'numeric',
      })
    : null

  const normalizedBody = normalizePortableText(post.body)

  // JSON-LD Article Schema
  const jsonLd = {
    '@context': 'https://schema.org',
    '@type': 'BlogPosting',
    headline: post.title,
    description: post.excerpt || '',
    image: coverUrl || `${siteUrl}${media.hero}`,
    datePublished: post.publishedAt,
    author: {
      '@type': 'Organization',
      name: post.author || business.name,
    },
    publisher: {
      '@type': 'Organization',
      name: business.name,
      url: siteUrl,
    },
    url: `${siteUrl}/blog/${slug}`,
    mainEntityOfPage: {
      '@type': 'WebPage',
      '@id': `${siteUrl}/blog/${slug}`,
    },
  }

  return (
    <>
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }}
      />

      <article className="bg-cream pb-16 pt-8 md:pt-12">
        <div className="mx-auto max-w-3xl px-4">
          {/* Back link */}
          <Link
            href="/blog"
            className="mb-6 inline-flex items-center gap-2 text-sm font-medium text-forest transition-colors hover:text-gold-deep"
          >
            <ArrowLeft size={16} />
            Back to Blog
          </Link>

          {/* Article Header */}
          <header className="mb-8">
            {post.categories && post.categories.length > 0 && (
              <div className="mb-4 flex flex-wrap gap-2">
                {post.categories.map((cat: string) => (
                  <Link
                    key={cat}
                    href={`/blog/category/${encodeURIComponent(cat)}`}
                    className="inline-flex items-center gap-1 rounded-full bg-tint px-3 py-1 text-xs font-semibold text-gold-deep transition-colors hover:bg-gold/20"
                  >
                    <Tag size={10} />
                    {cat}
                  </Link>
                ))}
              </div>
            )}

            <h1 className="mb-4 font-serif text-3xl font-bold leading-tight text-forest-dark md:text-4xl lg:text-[2.6rem]">
              {post.title}
            </h1>

            {post.excerpt && (
              <p className="mb-5 text-base leading-relaxed text-ink/70 md:text-lg">
                {post.excerpt}
              </p>
            )}

            <div className="flex flex-wrap items-center gap-5 border-b border-line pb-5 text-sm text-ink/55">
              {post.author && (
                <span className="flex items-center gap-1.5">
                  <User size={14} className="text-gold-deep" />
                  {post.author}
                </span>
              )}
              {formattedDate && (
                <span className="flex items-center gap-1.5">
                  <CalendarDays size={14} className="text-gold-deep" />
                  {formattedDate}
                </span>
              )}
            </div>
          </header>

          {/* Featured Cover Image */}
          {coverUrl && (
            <div className="relative mb-10 aspect-[16/9] w-full overflow-hidden rounded-2xl border border-line bg-tint shadow-md">
              <Image
                src={coverUrl}
                alt={post.coverImage?.alt || post.title}
                fill
                className="object-cover"
                priority
                sizes="(max-width: 768px) 100vw, 768px"
              />
            </div>
          )}

          {/* Article Body Container */}
          <div className="card px-6 py-8 sm:px-10 sm:py-10">
            {normalizedBody.length > 0 ? (
              <div>
                <PortableText value={normalizedBody} components={portableTextComponents} />
              </div>
            ) : (
              <p className="italic text-ink/60">No content yet.</p>
            )}

            {/* Tags */}
            {post.tags && post.tags.length > 0 && (
              <div className="mt-10 flex flex-wrap gap-2 border-t border-line pt-6">
                <span className="mr-1 self-center text-xs font-semibold text-ink/50">Tags:</span>
                {post.tags.map((tag: string) => (
                  <span
                    key={tag}
                    className="rounded-full bg-tint px-3 py-1 text-xs font-medium text-forest/80"
                  >
                    #{tag}
                  </span>
                ))}
              </div>
            )}
          </div>

          {/* Related Posts */}
          <RelatedPosts posts={post.relatedPosts ?? []} />

          {/* Footer CTA */}
          <div className="mt-14 rounded-2xl border border-gold/30 bg-forest-dark p-8 text-center text-white shadow-md">
            <p className="text-xs font-bold uppercase tracking-[0.25em] text-gold/90">
              Agona Swedru • Central Region
            </p>
            <h3 className="mt-2 font-serif text-2xl font-semibold text-white">
              Stay With Us at Royal Solwezi Lodge
            </h3>
            <p className="mx-auto mt-2 max-w-lg text-sm leading-relaxed text-white/75">
              Enjoy Executive, Deluxe, or Standard rooms, 24/7 reception, standby power, and our cool Summer Hut.
            </p>
            <div className="mt-6 flex flex-wrap justify-center gap-3">
              <Link href="/book" className="btn btn-gold">
                Make a Reservation
              </Link>
              <Link href="/rooms" className="btn btn-line">
                Explore Rooms
              </Link>
            </div>
          </div>
        </div>
      </article>
    </>
  )
}
