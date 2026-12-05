import type { Metadata } from "next";
import { Inter, Playfair_Display } from "next/font/google";
import "./globals.css";
import SiteLayout from "@/components/SiteLayout";
import { business, siteUrl } from "@/data/business";
import { media } from "@/data/media";

// Self-hosted at build time: no render-blocking request to Google Fonts and no layout shift on swap.
// Both are variable fonts, so one file covers every weight. Italic Playfair is left out
// (only blog quotes use it and the browser slants the regular face), which saves a ~40 KB font download.
const sans = Inter({ subsets: ["latin"], variable: "--font-sans", display: "swap" });
const serif = Playfair_Display({ subsets: ["latin"], variable: "--font-serif", display: "swap" });

const googleVerification = process.env.NEXT_PUBLIC_GOOGLE_SITE_VERIFICATION;

export const metadata: Metadata = {
  metadataBase: new URL(siteUrl),
  title: {
    default: `${business.name} | Accommodation & Lodge in Agona Swedru, Ghana`,
    template: `%s | ${business.name}`,
  },
  description: `Welcome to ${business.name} in Agona Swedru, Central Region, Ghana. 17 comfortable guest rooms (Executive, Deluxe & Standard), peaceful summer hut relaxation, conference hall, and authentic hospitality.`,
  keywords: [
    "Royal Solwezi Lodge",
    "Royal Solwezi",
    "Hotels in Agona Swedru",
    "Lodging Agona Swedru",
    "Agona Swedru guest house",
    "Ekwamkrom Police Barrier hotel",
    "Central Region Ghana lodge",
    "Executive rooms Agona Swedru",
    "Deluxe rooms Agona Swedru",
    "Conference hall Agona Swedru",
    "Summer hut Agona Swedru",
    "Affordable rooms Swedru",
  ],
  authors: [{ name: business.name }],
  creator: business.name,
  publisher: business.name,
  robots: {
    index: true,
    follow: true,
    googleBot: {
      index: true,
      follow: true,
      "max-video-preview": -1,
      "max-image-preview": "large",
      "max-snippet": -1,
    },
  },
  alternates: {
    canonical: siteUrl,
  },
  openGraph: {
    title: `${business.name} | Peaceful Lodging in Agona Swedru`,
    description: `17 air-conditioned and fan-cooled rooms, breezy summer hut, conference hall, and event grounds in Agona Swedru, Ghana.`,
    url: siteUrl,
    siteName: business.name,
    locale: "en_GH",
    type: "website",
    images: [
      {
        url: `${siteUrl}${media.hero}`,
        ...media.heroSize,
        alt: `${business.name} - Front View & Summer Hut`,
      },
    ],
  },
  twitter: {
    card: "summary_large_image",
    title: `${business.name} | Agona Swedru, Ghana`,
    description: `Stay in serene comfort at Royal Solwezi Lodge in Agona Swedru, Central Region, Ghana.`,
    images: [`${siteUrl}${media.hero}`],
  },
  icons: {
    icon: [{ url: "/icon-48.png", sizes: "48x48", type: "image/png" }],
    apple: "/apple-touch-icon.png",
  },
  verification: {
    google: googleVerification || "GjEZwEuaUdlCm7EfFKzPTiKtPqyb4CtclzSn7Vse5C0",
  },
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className={`${sans.variable} ${serif.variable}`}>
      <body>
        <SiteLayout>{children}</SiteLayout>
      </body>
    </html>
  );
}
