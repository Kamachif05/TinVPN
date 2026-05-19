"use client";

import { useState } from "react";
import Link from "next/link";
import { Menu, X, Shield, Send } from "lucide-react";
import { config } from "@/lib/config";
import { cn } from "@/lib/utils";

const navLinks = [
  { href: "#features", label: "Возможности" },
  { href: "#protocols", label: "Протоколы" },
  { href: "#how-it-works", label: "Как это работает" },
  { href: "#faq", label: "FAQ" },
];

export function Header() {
  const [mobileOpen, setMobileOpen] = useState(false);

  return (
    <header className="sticky top-0 z-50 border-b border-white/[0.06] bg-background/80 backdrop-blur-md">
      <div className="mx-auto flex max-w-7xl items-center justify-between px-4 py-4 lg:px-8">
        <Link href="/" className="flex items-center gap-2">
          <Shield className="h-6 w-6 text-accent" />
          <span className="text-xl font-bold tracking-tight text-white">
            {config.brand.name}
          </span>
        </Link>

        <nav className="hidden items-center gap-8 md:flex">
          {navLinks.map((link) => (
            <a
              key={link.href}
              href={link.href}
              className="text-sm font-medium text-text-muted transition-colors hover:text-text"
            >
              {link.label}
            </a>
          ))}
          <a
            href="/api/telegram-redirect?source=header"
            className={cn(
              "inline-flex items-center gap-2 rounded-button px-4 py-2 text-sm font-semibold transition-all",
              "bg-accent text-background hover:bg-accent-hover hover:shadow-glow"
            )}
          >
            <Send className="h-4 w-4" />
            Открыть в Telegram
          </a>
        </nav>

        <button
          className="md:hidden text-text-muted"
          onClick={() => setMobileOpen(!mobileOpen)}
          aria-label="Toggle menu"
        >
          {mobileOpen ? <X className="h-6 w-6" /> : <Menu className="h-6 w-6" />}
        </button>
      </div>

      {mobileOpen && (
        <div className="border-t border-white/[0.06] bg-surface px-4 py-4 md:hidden">
          <div className="flex flex-col gap-4">
            {navLinks.map((link) => (
              <a
                key={link.href}
                href={link.href}
                className="text-base font-medium text-text-muted transition-colors hover:text-text"
                onClick={() => setMobileOpen(false)}
              >
                {link.label}
              </a>
            ))}
            <a
              href="/api/telegram-redirect?source=header"
              className={cn(
                "inline-flex items-center justify-center gap-2 rounded-button px-4 py-3 text-sm font-semibold transition-all",
                "bg-accent text-background hover:bg-accent-hover"
              )}
            >
              <Send className="h-4 w-4" />
              Открыть в Telegram
            </a>
          </div>
        </div>
      )}
    </header>
  );
}
