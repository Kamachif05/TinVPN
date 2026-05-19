import Link from "next/link";
import { Shield, Globe } from "lucide-react";
import { config } from "@/lib/config";

export function Footer() {
  return (
    <footer className="border-t border-white/[0.06] bg-background">
      <div className="mx-auto max-w-7xl px-4 py-12 lg:px-8">
        <div className="flex flex-col items-start justify-between gap-8 sm:flex-row sm:items-center">
          <div className="flex items-center gap-2">
            <Shield className="h-5 w-5 text-accent"></Shield>
            <span className="text-lg font-bold tracking-tight text-white">
              {config.brand.name}
            </span>
          </div>

          <nav className="flex flex-wrap gap-x-6 gap-y-2 text-sm">
            <Link
              href="/privacy/"
              className="text-text-muted transition-colors hover:text-text"
            >
              Политика конфиденциальности
            </Link>
            <Link
              href="/terms/"
              className="text-text-muted transition-colors hover:text-text"
            >
              Оферта
            </Link>
            <a
              href={`/api/telegram-redirect?source=footer&target=support`}
              className="text-text-muted transition-colors hover:text-text"
            >
              Поддержка
            </a>
          </nav>

          <div className="flex items-center gap-2 text-sm text-text-muted">
            <Globe className="h-4 w-4"></Globe>
            <span>Русский</span>
          </div>
        </div>

        <div className="mt-8 border-t border-white/[0.04] pt-8 text-center text-xs text-text-muted/60">
          © {new Date().getFullYear()} {config.brand.name}. Все права защищены.
        </div>
      </div>
    </footer>
  );
}
