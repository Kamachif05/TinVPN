import type { Metadata } from "next";
import { FAQ } from "@/components/sections/FAQ";

export const metadata: Metadata = {
  title: "FAQ",
  description: "Ответы на частые вопросы о TinVPN, WireGuard и VLESS.",
};

export default function FAQPage() {
  return (
    <div className="pt-10">
      <section className="bg-background pb-12">
        <div className="mx-auto max-w-3xl px-4 text-center lg:px-8">
          <h1 className="text-3xl font-bold tracking-tight text-white sm:text-4xl">
            Частые вопросы
          </h1>
          <p className="mt-3 text-text-muted">
            Если не нашли ответ — напишите в поддержку через Telegram.
          </p>
        </div>
      </section>
      <FAQ />
    </div>
  );
}
