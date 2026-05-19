"use client";

import { motion } from "framer-motion";
import { MessageCircle, ListChecks, QrCode } from "lucide-react";

const steps = [
  {
    number: "01",
    title: "Открой бота в Telegram",
    description:
      "Перейди по ссылке на @TinVPNbot и нажми Start. Никакой регистрации и паролей.",
    icon: MessageCircle,
  },
  {
    number: "02",
    title: "Выбери протокол и устройство",
    description:
      "Бот предложит WireGuard или VLESS Reality, а также список платформ — от iOS до роутера.",
    icon: ListChecks,
  },
  {
    number: "03",
    title: "Получи ключ или QR-код",
    description:
      "Сканируй QR в клиенте или импортируй конфиг одним тапом. Подключение за 10 секунд.",
    icon: QrCode,
  },
];

export function HowItWorks() {
  return (
    <section id="how-it-works" className="bg-background py-20 lg:py-28">
      <div className="mx-auto max-w-7xl px-4 lg:px-8">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, margin: "-100px" }}
          transition={{ duration: 0.5 }}
          className="text-center"
        >
          <h2 className="text-3xl font-bold tracking-tight text-white sm:text-4xl">
            Как это работает
          </h2>
          <p className="mt-3 text-text-muted">
            Три шага от желания до подключения.
          </p>
        </motion.div>

        <div className="mt-12 grid gap-8 lg:grid-cols-2 lg:gap-12 items-center">
          <div className="space-y-8">
            {steps.map((step, index) => {
              const Icon = step.icon;
              return (
                <motion.div
                  key={step.number}
                  initial={{ opacity: 0, y: 20 }}
                  whileInView={{ opacity: 1, y: 0 }}
                  viewport={{ once: true, margin: "-60px" }}
                  transition={{ duration: 0.5, delay: index * 0.1 }}
                  className="flex gap-5"
                >
                  <div className="flex h-12 w-12 shrink-0 items-center justify-center rounded-full border border-white/[0.08] bg-surface text-sm font-bold text-accent font-mono">
                    {step.number}
                  </div>
                  <div>
                    <h3 className="text-lg font-semibold text-white">
                      {step.title}
                    </h3>
                    <p className="mt-1 text-sm leading-relaxed text-text-muted">
                      {step.description}
                    </p>
                  </div>
                </motion.div>
              );
            })}
          </div>

          <motion.div
            initial={{ opacity: 0, scale: 0.96 }}
            whileInView={{ opacity: 1, scale: 1 }}
            viewport={{ once: true, margin: "-100px" }}
            transition={{ duration: 0.6, delay: 0.2 }}
            className="hidden lg:block"
          >
            <div className="rounded-card border border-white/[0.06] bg-surface p-6">
              {/* Mock Telegram bot UI */}
              <div className="space-y-4">
                <div className="flex items-center gap-3 border-b border-white/[0.06] pb-4">
                  <div className="h-10 w-10 rounded-full bg-accent/20 flex items-center justify-center">
                    <MessageCircle className="h-5 w-5 text-accent" />
                  </div>
                  <div>
                    <div className="text-sm font-semibold text-white">
                      TinVPN Bot
                    </div>
                    <div className="text-xs text-success flex items-center gap-1">
                      <span className="inline-block h-1.5 w-1.5 rounded-full bg-success" />
                      онлайн
                    </div>
                  </div>
                </div>

                <div className="space-y-3">
                  <div className="rounded-xl rounded-tl-sm bg-accent/10 px-4 py-3 text-sm text-text border border-accent/10 max-w-[85%]">
                    Выберите протокол:
                  </div>
                  <div className="flex flex-wrap gap-2">
                    <span className="rounded-lg bg-background px-3 py-2 text-xs font-mono text-text border border-white/[0.06]">
                      WireGuard
                    </span>
                    <span className="rounded-lg bg-background px-3 py-2 text-xs font-mono text-text border border-white/[0.06]">
                      VLESS Reality
                    </span>
                  </div>

                  <div className="rounded-xl rounded-tl-sm bg-accent/10 px-4 py-3 text-sm text-text border border-accent/10 max-w-[85%]">
                    Ваш QR-код:
                  </div>
                  <div className="flex gap-1 w-32">
                    {Array.from({ length: 25 }).map((_, i) => (
                      <div
                        key={i}
                        className={`h-3 w-3 rounded-sm ${
                          [0, 1, 3, 4, 5, 9, 10, 14, 15, 19, 20, 22, 23, 24].includes(i)
                            ? "bg-white"
                            : "bg-white/10"
                        }`}
                      />
                    ))}
                  </div>
                </div>
              </div>
            </div>
          </motion.div>
        </div>
      </div>
    </section>
  );
}
