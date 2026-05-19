"use client";

import { motion } from "framer-motion";
import { ArrowRight, Terminal } from "lucide-react";
import { config } from "@/lib/config";
import { cn } from "@/lib/utils";
import { track } from "@/lib/analytics";

export function Hero() {
  return (
    <section className="relative overflow-hidden bg-background pt-16 pb-24 lg:pt-24 lg:pb-32">
      {/* Subtle grid background */}
      <div
        className="pointer-events-none absolute inset-0 opacity-[0.03]"
        style={{
          backgroundImage:
            "linear-gradient(rgba(255,255,255,0.1) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,0.1) 1px, transparent 1px)",
          backgroundSize: "40px 40px",
        }}
      />

      {/* Radial gradient */}
      <div className="pointer-events-none absolute -top-40 left-1/2 h-[600px] w-[600px] -translate-x-1/2 rounded-full bg-secondary/10 blur-[120px]"></div>

      <div className="relative mx-auto max-w-7xl px-4 lg:px-8">
        <div className="grid items-center gap-12 lg:grid-cols-2">
          <motion.div
            initial={{ opacity: 0, y: 24 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, ease: "easeOut" }}
          >
            <h1 className="text-4xl font-bold leading-tight tracking-tight text-white sm:text-5xl lg:text-6xl">
              Свой VPN.
              <br />
              <span className="text-gradient">Без логов, без обещаний</span>
              — просто работает.
            </h1>

            <p className="mt-6 max-w-xl text-lg leading-8 text-text-muted">
              WireGuard и Xray VLESS Reality на собственных серверах. Быстро,
              технически честно, без маркетингового мусора.
            </p>

            <div className="mt-8 flex flex-col gap-4 sm:flex-row">
              <a
                href="/api/telegram-redirect?source=hero"
                onClick={() => track("cta_click", { location: "hero" })}
                className={cn(
                  "inline-flex items-center justify-center gap-2 rounded-button px-6 py-3 text-base font-semibold transition-all",
                  "bg-accent text-background hover:bg-accent-hover hover:shadow-glow-strong -translate-y-px"
                )}
              >
                Получить ключ в Telegram
                <ArrowRight className="h-4 w-4" />
              </a>

              <a
                href="#how-it-works"
                className={cn(
                  "inline-flex items-center justify-center gap-2 rounded-button px-6 py-3 text-base font-semibold transition-all",
                  "border border-white/[0.08] text-text hover:border-white/[0.16] hover:bg-white/[0.04]"
                )}
              >
                Как это работает
              </a>
            </div>

            <p className="mt-6 text-xs font-medium tracking-wide text-text-muted/80">
              Без регистрации · Без оплаты на сайте · Ключ за 30 секунд
            </p>
          </motion.div>

          <motion.div
            initial={{ opacity: 0, scale: 0.96 }}
            animate={{ opacity: 1, scale: 1 }}
            transition={{ duration: 0.7, delay: 0.15, ease: "easeOut" }}
            className="hidden lg:block"
          >
            <div className="relative rounded-card border border-white/[0.06] bg-surface p-6 shadow-xl">
              <div className="flex items-center gap-2 border-b border-white/[0.04] pb-4">
                <div className="h-3 w-3 rounded-full bg-red-400/80"></div>
                <div className="h-3 w-3 rounded-full bg-yellow-400/80"></div>
                <div className="h-3 w-3 rounded-full bg-green-400/80"></div>
                <span className="ml-2 text-xs text-text-muted font-mono">terms://tinvpn</span>
              </div>
              <div className="mt-4 font-mono text-sm leading-relaxed">
                <span className="text-green-400">$</span>{` `}
                <span className="text-text">curl -s https://tinvpn.ru/api/config | jq</span>
                <div className="mt-2 rounded bg-background p-3 text-xs text-text-muted">
                  <div>{`{`}</div>
                  <div className="pl-2">{`  "protocol": "vless",`}</div>
                  <div className="pl-2">{`  "security": "reality",`}</div>
                  <div className="pl-2">{`  "flow": "xtls-rprx-vision",`}</div>
                  <div className="pl-2">
                    {`  "server": "tinvpn.ru",`}
                  </div>
                  <div className="pl-2">{`  "port": 443`}</div>
                  <div>{`}`}</div>
                </div>
                <div className="mt-2 flex items-center gap-2">
                  <Terminal className="h-4 w-4 text-secondary"></Terminal>
                  <span className="text-text-muted">QR-код скопирован в буфер</span>
                </div>
              </div>

              {/* Decorative QR code */}
              <div className="absolute -bottom-4 -right-4 hidden h-28 w-28 rounded-xl border border-white/[0.06] bg-background p-2 shadow-lg xl:block">
                <div className="grid h-full w-full grid-cols-6 grid-rows-6 gap-0.5">
                  {Array.from({ length: 36 }).map((_, i) => (
                    <div
                      key={i}
                      className={`${
                        [0, 1, 2, 5, 6, 12, 17, 23, 28, 30, 31, 34, 35].includes(i)
                          ? "bg-white"
                          : "bg-transparent"
                      }`}
                    />
                  ))}
                </div>
              </div>
            </div>
          </motion.div>
        </div>
      </div>
    </section>
  );
}
