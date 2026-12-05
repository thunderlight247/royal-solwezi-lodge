import Link from "next/link";
import { MapPin, ChevronDown } from "lucide-react";
import SafeImage from "./SafeImage";
import { media } from "@/data/media";

// Server-rendered with CSS entrance animations, so the headline shows on first paint
// instead of waiting for JavaScript to hydrate.
const enter = "motion-safe:animate-fade-up";
const delay = (i: number) => ({ animationDelay: `${120 + i * 100}ms` });

export default function Hero() {
  return (
    <section className="relative isolate flex min-h-[82svh] flex-col items-center text-white md:min-h-[88vh] md:items-end">
      <SafeImage src={media.hero} alt="Royal Solwezi Lodge, a serene lodge in Agona Swedru" sizes="100vw" priority quality={60} className="-z-10 object-cover" />

      {/* Multi-stop gradient for better text legibility */}
      <div className="absolute inset-0 -z-10 bg-gradient-to-b from-black/45 via-black/50 to-black/85 md:bg-gradient-to-t md:from-black/85 md:via-black/40 md:to-black/20" />

      {/* Subtle vignette on sides */}
      <div className="absolute inset-0 -z-10 bg-[radial-gradient(ellipse_at_center,transparent_50%,rgba(0,0,0,0.35)_100%)]" />

      <div
        className="mx-auto flex w-full max-w-6xl flex-1 flex-col justify-end px-5 py-14 text-center md:px-6 md:pb-16 md:text-left"
      >
        <p style={delay(0)} className={`${enter} mx-auto inline-flex items-center gap-2 self-start rounded-full border border-white/20 bg-black/25 px-4 py-2 text-sm backdrop-blur-sm md:mx-0`}>
          <MapPin size={14} className="text-gold" /> Agona Swedru, Central Region, Ghana
        </p>

        <h1 style={delay(1)} className={`${enter} mx-auto mt-5 max-w-3xl font-serif text-4xl leading-[1.06] text-white [text-shadow:0_2px_18px_rgba(0,0,0,0.45)] md:mx-0 md:text-6xl lg:text-7xl`}>
          Serene Lodging &amp; Summer Hut Relaxation
        </h1>

        <p style={delay(2)} className={`${enter} mx-auto mt-5 max-w-xl text-base leading-relaxed text-white/90 [text-shadow:0_1px_12px_rgba(0,0,0,0.55)] md:mx-0 md:text-lg`}>
          Seventeen comfortable rooms (Executive, Deluxe &amp; Standard), conference room, laundry service, and a relaxing summer hut on our secure compound.
        </p>

        <div style={delay(3)} className={`${enter} mt-8 flex flex-wrap justify-center gap-3 md:justify-start`}>
          <Link href="/book" className="btn btn-gold shadow-lg shadow-gold/20">Reserve Your Room</Link>
          <Link href="/rooms" className="btn btn-line">Explore Rooms</Link>
        </div>

        {/* Trust signals */}
        <div style={delay(4)} className={`${enter} mt-10 flex flex-wrap justify-center gap-x-8 gap-y-3 text-sm text-white/75 md:justify-start`}>
          {[
            ["17", "Guest Rooms"],
            ["3", "Categories (AC & Fan)"],
            ["30–40", "Conference Room"],
            ["📍", "Agona Swedru"],
          ].map(([value, label]) => (
            <div key={label} className="flex items-center gap-2">
              <span className="font-serif text-lg font-bold text-gold">{value}</span>
              <span>{label}</span>
            </div>
          ))}
        </div>
      </div>

      {/* Scroll indicator */}
      <div style={{ animationDelay: "1200ms" }} className="absolute bottom-6 left-1/2 hidden -translate-x-1/2 motion-safe:animate-fade-up md:block" aria-hidden="true">
        <div className="motion-safe:animate-nudge">
          <ChevronDown size={28} className="text-white/60" strokeWidth={1.5} />
        </div>
      </div>
    </section>
  );
}
