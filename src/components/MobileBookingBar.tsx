import Link from "next/link";
import { Phone, MessageCircle, CalendarCheck } from "lucide-react";
import { business } from "@/data/business";
import { whatsappUrl, hasWhatsApp } from "@/lib/whatsapp";

// Sticky booking bar on phones and tablets: call, WhatsApp, or go to the booking form in one tap.
// Hidden on large screens, where the header already shows "Book Now".
export default function MobileBookingBar() {
  const showWhatsApp = hasWhatsApp();
  const item = "flex flex-1 flex-col items-center justify-center gap-0.5 py-2 text-[11px] font-semibold";

  return (
    <nav
      aria-label="Quick booking"
      className="fixed inset-x-0 bottom-0 z-40 border-t border-line bg-white/95 pb-[env(safe-area-inset-bottom)] shadow-[0_-4px_16px_rgba(7,61,7,0.08)] backdrop-blur-sm lg:hidden"
    >
      <div className="mx-auto flex max-w-xl items-stretch gap-2 px-3 py-2">
        {business.phone && (
          <a href={`tel:${business.phone.replace(/[^\d+]/g, "")}`} className={`${item} rounded-xl text-forest hover:bg-forest/5`}>
            <Phone size={20} aria-hidden="true" />
            Call
          </a>
        )}
        {showWhatsApp && (
          <a
            href={whatsappUrl(`Hello ${business.name}, I would like to check room availability.`)}
            target="_blank"
            rel="noopener noreferrer"
            className={`${item} rounded-xl text-green-700 hover:bg-[#25D366]/10`}
          >
            <MessageCircle size={20} aria-hidden="true" />
            WhatsApp
          </a>
        )}
        <Link href="/book" className={`${item} flex-[1.6] flex-row gap-2 rounded-xl bg-gold text-sm text-forest-dark hover:bg-gold-deep hover:text-white`}>
          <CalendarCheck size={18} aria-hidden="true" />
          Book Now
        </Link>
      </div>
    </nav>
  );
}
