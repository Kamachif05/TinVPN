"use client";

import { motion } from "framer-motion";
import { Check } from "lucide-react";
import { config } from "@/lib/config";
import { track } from "@/lib/analytics";
import { cn } from "@/lib/utils";

export function Pricing() {
  return (
    <section id="pricing" className="bg-background py-20 lg:py-28">
      <div className="mx-auto max-w-7xl px-4 lg:px-8">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, margin: "-100px" }}
          transition={{ duration: 0.5 }}
          className="text-center"
        >
          <h2 className="text-3xl font-bold tracking-tight text-white sm:text-4xl">
            Тарифы
          </h2>
          <p className="mt-3 text-text-muted">
            Пока — заглушка. Ключи выдаются бесплатно в боте.
          </p>
        </motion.div>

        <div className="mt-12 grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
          {config.plans.map((plan, index) => {
            const href = config.billing.enabled
              ? `/checkout/${plan.id}`
              : `/api/telegram-redirect?source=pricing&plan=${plan.id}`;

            return (
              <motion.div
                key={plan.id}
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true, margin: "-80px" }}
                transition={{ duration: 0.5, delay: index * 0.1 }}
                className={cn(
                  "flex flex-col rounded-card border bg-surface p-6 transition-all",
                  plan.highlighted
                    ? "border-accent/40 shadow-glow"
                    : "border-white/[0.06] hover:border-white/[0.1]"
                )}
              >
                <div className="flex items-center justify-between">
                  <span className="text-lg font-semibold text-white">{plan.name}</span>
                  {plan.highlighted && (
                    <span className="rounded-full bg-accent/10 px-2.5 py-0.5 text-xs font-medium text-accent">
                      Популярный
                    </span>
                  )}
                </div>

                <div className="mt-4 flex items-baseline gap-1">
                  <span className="text-4xl font-bold text-white">
                    {plan.price > 0 ? `${plan.price} ₽` : "Бесплатно"}
                  </span>
                  {plan.price > 0 && (
                    <span className="text-sm text-text-muted">/ {plan.period}</span>
                  )}
                </div>

                <ul className="mt-6 space-y-3">
                  {plan.features.map((feature) => (
                    <li key={feature} className="flex items-start gap-3 text-sm text-text">
                      <Check className="mt-0.5 h-4 w-4 shrink-0 text-success" />
                      <span>{feature}</span>
                    </li>
                  ))}
                </ul>

                <a
                  href={href}
                  onClick={() =>
                    track("plan_cta_click", { plan_id: plan.id, source: "pricing" })
                  }
                  className={cn(
                    "mt-8 inline-flex w-full items-center justify-center rounded-button px-4 py-2.5 text-sm font-semibold transition-all",
                    plan.highlighted
                      ? "bg-accent text-background hover:bg-accent-hover hover:shadow-glow-strong"
                      : "border border-white/[0.08] text-text hover:border-white/[0.16] hover:bg-white/[0.04]"
                  )}
                >
                  {plan.ctaLabel}
                </a>
              </motion.div>
            );
          })}
        </div>
      </div>
    </section>
  );
}
