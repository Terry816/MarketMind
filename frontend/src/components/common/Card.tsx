import type { HTMLAttributes, ReactNode } from "react";

interface CardProps extends HTMLAttributes<HTMLElement> {
  children: ReactNode;
  title?: string;
}

export default function Card({ children, className = "", title, ...props }: CardProps) {
  return (
    <section className={`card ${className}`.trim()} {...props}>
      {title ? <h2 className="card__title">{title}</h2> : null}
      {children}
    </section>
  );
}
