"use client";
import { useRef } from "react";

// Subtle 3D tilt on mouse hover. Plain CSS transitions instead of a spring library,
// and it does nothing on touch screens, where hover tilt can't be seen anyway.
export default function TiltCard({
  children,
  className = "",
}: {
  children: React.ReactNode;
  className?: string;
}) {
  const ref = useRef<HTMLDivElement>(null);
  const set = (rx: number, ry: number, sc: number) => {
    if (ref.current) ref.current.style.transform = `perspective(900px) rotateX(${rx}deg) rotateY(${ry}deg) scale(${sc})`;
  };

  return (
    <div
      ref={ref}
      className={className}
      style={{ transition: "transform 300ms cubic-bezier(0.22,1,0.36,1), box-shadow 300ms" }}
      onPointerMove={(e) => {
        if (e.pointerType !== "mouse") return;
        const r = e.currentTarget.getBoundingClientRect();
        set(-((e.clientY - r.top) / r.height - 0.5) * 3, ((e.clientX - r.left) / r.width - 0.5) * 3, 1.015);
      }}
      onPointerLeave={() => set(0, 0, 1)}
    >
      {children}
    </div>
  );
}
