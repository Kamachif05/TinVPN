"use client";

import { motion } from "framer-motion";
import { ArrowRight } from "lucide-react";
import { config } from "@/lib/config";
import { track } from "@/lib/analytics";

export function CTA() {
  return (
    <section className="relative overflow-hidden py-20 lg:py-28">
      <div className="absolute inset-0 bg-gradient-to-br from-secondary/20 via-background to-accent/10"></div>
      <div className="pointer-events-none absolute -top-24 left-1/2 h-64 w-64 -translate-x-1/2 rounded-full bg-accent/10 blur-[100px]"></div>

      <div className="relative mx-auto max-w-4xl px-4 text-center lg:px-8">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, margin: "-100px" }}
          transition={{ duration: 0.6 }}
        >
          <h2 className="text-3xl font-bold tracking-tight text-white sm:text-4xl lg:text-5xl">
            Готов попробовать?
          </h2>

          <p className="mt-4 text-lg text-text-muted">
            3 дня бесплатно. Без карты. Без регистрации на сайте.
          </p>

          <a
            href="/api/telegram-redirect?source=final_cta"
            onClick={() => track("cta_click", { location: "final_cta" })}
            className="mt-8 inline-flex items-center justify-center gap-2 rounded-button bg-accent px-8 py-3.5 text-base font-semibold text-background transition-all hover:bg-accent-hover hover:shadow-glow-strong"
          >
            Получить ключ в Telegram
            <ArrowRight className="h-4 w-4" />
          </a>

          <p className="mt-4 text-xs text-text-muted/70">
            Нажимая, вы перейдёте в Telegram к боту {config.brand.name}
          </p>
        </motion.div>
      </div>
    </section>
  );
}
