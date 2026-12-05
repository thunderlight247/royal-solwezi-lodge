export const apiVersion =
  process.env.NEXT_PUBLIC_SANITY_API_VERSION || '2024-01-01'

export const dataset = process.env.NEXT_PUBLIC_SANITY_DATASET || 'production'

// The blog and /studio need a Sanity project. Without one the site still builds
// and the blog shows its "Coming Soon" state.
export const sanityConfigured = Boolean(process.env.NEXT_PUBLIC_SANITY_PROJECT_ID)

export const projectId = process.env.NEXT_PUBLIC_SANITY_PROJECT_ID || 'not-configured'

export const studioUrl = '/studio'
