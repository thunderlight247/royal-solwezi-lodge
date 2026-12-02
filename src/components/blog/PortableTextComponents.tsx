import { PortableTextComponents } from '@portabletext/react'
import { urlFor } from '@/sanity/image'
import Image from 'next/image'
import type { ReactNode } from 'react'

function parseSanityImageDimensions(ref?: string): { width: number; height: number } | null {
  if (!ref) return null
  const match = /-(\d+)x(\d+)-/.exec(ref)
  if (!match) return null
  return { width: Number(match[1]), height: Number(match[2]) }
}

function isBlankChildren(children: ReactNode): boolean {
  if (children === null || children === undefined || children === false) return true
  if (typeof children === 'string') return children.trim().length === 0
  if (Array.isArray(children)) return children.every((c) => isBlankChildren(c))
  return false
}

/**
 * Strips stray leading newlines in Sanity Studio blocks (commonly added when pasting text)
 * while preserving internal line breaks (Shift+Enter) so live layout matches the editor.
 */
// eslint-disable-next-line @typescript-eslint/no-explicit-any
export function normalizePortableText(blocks: any[]): any[] {
  if (!Array.isArray(blocks)) return []
  return blocks.map((block) => {
    if (block?._type !== 'block' || !Array.isArray(block.children) || block.children.length === 0) {
      return block
    }
    const first = block.children[0]
    if (typeof first?.text === 'string' && /^\n+/.test(first.text)) {
      return {
        ...block,
        children: [{ ...first, text: first.text.replace(/^\n+/, '') }, ...block.children.slice(1)],
      }
    }
    return block
  })
}

export const portableTextComponents: PortableTextComponents = {
  types: {
    image: ({ value }) => {
      const ref: string | undefined = value?.asset?._ref
      if (!ref) return null
      const dims = parseSanityImageDimensions(ref)
      const isPortrait = dims ? dims.height > dims.width : false

      return (
        <figure className="my-8">
          <div className="overflow-hidden rounded-2xl border border-line bg-tint/40 shadow-sm">
            <Image
              src={urlFor(value).width(1200).fit('max').auto('format').url()}
              alt={value.alt || 'Royal Solwezi Lodge blog image'}
              width={dims?.width ?? 1200}
              height={dims?.height ?? 800}
              className={
                isPortrait
                  ? 'mx-auto max-h-[70vh] w-auto max-w-full object-contain'
                  : 'h-auto w-full object-cover'
              }
              sizes="(max-width: 768px) 100vw, 768px"
            />
          </div>
          {value.caption && (
            <figcaption className="mt-2.5 text-center text-sm italic text-ink/60">
              {value.caption}
            </figcaption>
          )}
        </figure>
      )
    },
  },
  block: {
    h1: ({ children }) => (
      <h1 className="mt-10 mb-4 font-serif text-3xl font-bold leading-snug text-forest-dark md:text-4xl">
        {children}
      </h1>
    ),
    h2: ({ children }) => (
      <h2 className="mt-9 mb-3 font-serif text-2xl font-bold leading-snug text-forest-dark md:text-[1.7rem]">
        {children}
      </h2>
    ),
    h3: ({ children }) => (
      <h3 className="mt-7 mb-2.5 font-serif text-xl font-bold leading-snug text-forest">
        {children}
      </h3>
    ),
    h4: ({ children }) => (
      <h4 className="mt-7 mb-2 font-serif text-lg font-bold leading-snug text-forest md:text-xl">
        {children}
      </h4>
    ),
    h5: ({ children }) => (
      <h5 className="mt-5 mb-2 font-serif text-base font-bold text-forest">{children}</h5>
    ),
    h6: ({ children }) => (
      <h6 className="mt-4 mb-1.5 font-sans text-sm font-bold uppercase tracking-wider text-gold-deep">
        {children}
      </h6>
    ),
    normal: ({ children }) => {
      if (isBlankChildren(children)) {
        return <div className="h-3" aria-hidden="true" />
      }
      return <p className="mb-5 text-[17px] leading-[1.8] text-ink/85">{children}</p>
    },
    blockquote: ({ children }) => (
      <blockquote className="my-7 rounded-r-xl border-l-4 border-gold bg-tint/70 px-5 py-4 font-serif text-lg italic leading-relaxed text-forest-dark">
        {children}
      </blockquote>
    ),
  },
  list: {
    bullet: ({ children }) => (
      <ul className="mb-6 ml-6 list-disc space-y-2 text-[17px] text-ink/85 marker:text-gold-deep">
        {children}
      </ul>
    ),
    number: ({ children }) => (
      <ol className="mb-6 ml-6 list-decimal space-y-2 text-[17px] text-ink/85 marker:font-semibold marker:text-forest">
        {children}
      </ol>
    ),
  },
  listItem: {
    bullet: ({ children }) => <li className="pl-1 leading-[1.75]">{children}</li>,
    number: ({ children }) => <li className="pl-1 leading-[1.75]">{children}</li>,
  },
  marks: {
    strong: ({ children }) => <strong className="font-semibold text-forest-dark">{children}</strong>,
    em: ({ children }) => <em className="italic">{children}</em>,
    underline: ({ children }) => <u className="decoration-gold/70 underline-offset-4">{children}</u>,
    'strike-through': ({ children }) => <s className="text-ink/55">{children}</s>,
    code: ({ children }) => (
      <code className="rounded bg-tint px-1.5 py-0.5 font-mono text-sm text-forest-dark">
        {children}
      </code>
    ),
    link: ({ value, children }) => (
      <a
        href={value?.href}
        target={value?.href?.startsWith('http') ? '_blank' : '_self'}
        rel="noopener noreferrer"
        className="font-medium text-forest underline decoration-gold decoration-2 underline-offset-4 transition-colors hover:text-gold-deep"
      >
        {children}
      </a>
    ),
  },
}
