import type { Metadata } from 'next'
import { NextStudioLayout, metadata as studioMetadata, viewport } from 'next-sanity/studio'

// Keep the content editor out of search results.
export const metadata: Metadata = {
  ...studioMetadata,
  robots: { index: false, follow: false },
}
export { viewport }

export default function StudioLayout({ children }: { children: React.ReactNode }) {
  return <NextStudioLayout>{children}</NextStudioLayout>
}
