import type { Metadata } from "next";
import { config } from "@/lib/config";
import { Pricing } from "@/components/sections/Pricing";

export const metadata: Metadata = {
  title: "Тарифы",
  description: "Тарифные планы TinVPN. Скоро — оплата через Telegram.",
};

export default function PricingPage() {
  return (
    <div className="pt-10">
      <section className="bg-background pb-12">
        <div className="mx-auto max-w-7xl px-4 text-center lg:px-8">
          <h1 className="text-3xl font-bold tracking-tight text-white sm:text-4xl">
            Тарифы <span className="text-accent">— скоро</span>
          </h1>
          <p className="mt-3 text-text-muted">
            Оплата пока недоступна. Получите ключ бесплатно в боте{" "}
            <a
              href={`/api/telegram-redirect?source=pricing_page`}
              className="text-accent underline underline-offset-2 transition-colors hover:text-accent-hover"
            >
              @{config.telegram.botUrl.replace("https://t.me/", "")}
            </a>
            .
          </p>
        </div>
      </section>
      <Pricing />
    </div>
  );
}
