export default function Reveal({
  children,
  className = "",
}: {
  children: React.ReactNode;
  className?: string;
  delay?: number;
}) {
  // Keep SSR and crawler-rendered DOM immediately visible (no opacity: 0 waiting on scroll).
  return <div className={className}>{children}</div>;
}
