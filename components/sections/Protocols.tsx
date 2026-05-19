"use client";

import { motion } from "framer-motion";
import { config } from "@/lib/config";
import { cn } from "@/lib/utils";

export function Protocols() {
  return (
    <section id="protocols" className="bg-background py-20 lg:py-28">
      <div className="mx-auto max-w-7xl px-4 lg:px-8">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, margin: "-100px" }}
          transition={{ duration: 0.5 }}
          className="text-center"
        >
          <h2 className="text-3xl font-bold tracking-tight text-white sm:text-4xl">
            Протоколы
          </h2>
          <p className="mt-3 text-text-muted">
            Выбирай под задачу — скорость или устойчивость к DPI.
          </p>
        </motion.div>

        <div className="mt-12 grid gap-6 lg:grid-cols-2">
          {config.protocols.map((protocol, index) => (
            <motion.div
              key={protocol.id}
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true, margin: "-80px" }}
              transition={{ duration: 0.5, delay: index * 0.15 }}
              className={cn(
                "rounded-card border border-white/[0.06] bg-surface p-6 transition-all hover:border-white/[0.1]",
                "glow-border"
              )}
            >
              <div className="flex items-center gap-3">
                <div className="flex h-8 w-8 items-center justify-center rounded-md bg-accent/10 text-sm font-bold text-accent font-mono">
                  {protocol.id === "wireguard" ? "WG" : "VL"}
                </div>
                <h3 className="text-xl font-semibold text-white">
                  {protocol.name}
                </h3>
              </div>

              <p className="mt-3 text-sm leading-relaxed text-text-muted">
                {protocol.tagline}
              </p>

              <div className="mt-5">
                <span className="text-xs font-semibold uppercase tracking-wider text-text-muted/80">
                  Совместимые клиенты
                </span>
                <div className="mt-2 flex flex-wrap gap-2">
                  {protocol.clients.map((client) => (
                    <span
                      key={client}
                      className="rounded-md bg-background px-2.5 py-1 text-xs font-mono text-text-muted border border-white/[0.05]"
                    >
                      {client}
                    </span>
                  ))}
                </div>
              </div>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}
