import type { Config } from "tailwindcss";
export default {
  content: ["./src/**/*.{ts,tsx}"],
  theme: { extend: {
    colors: {
      forest: { DEFAULT: "#0b5a0b", dark: "#073d07" },
      gold: { DEFAULT: "#fdb413", deep: "#b97f00" },
      cream: "#fbf7ee",
      ink: "#1d2a1d",
      tint: "#f3ede0",
      line: "#e8e4db",
      navy: "#1e3155",
    },
    keyframes: {
      "fade-up": { from: { opacity: "0", transform: "translateY(18px)" }, to: { opacity: "1", transform: "none" } },
      "nudge": { "0%, 100%": { transform: "translateY(0)" }, "50%": { transform: "translateY(6px)" } },
    },
    animation: {
      "fade-up": "fade-up 0.72s cubic-bezier(0.22,1,0.36,1) both",
      "nudge": "nudge 1.6s ease-in-out infinite",
    },
    fontFamily: { serif: ["var(--font-serif)", "Georgia", "serif"], sans: ["var(--font-sans)", "system-ui", "sans-serif"] },
  } },
  plugins: [],
} satisfies Config;
