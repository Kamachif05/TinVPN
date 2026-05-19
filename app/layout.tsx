import type { Metadata } from "next";
import "./globals.css";
import { Header } from "@/components/sections/Header";
import { Footer } from "@/components/sections/Footer";

export const metadata: Metadata = {
  title: {
    default: "TinVPN — свой VPN без логов",
    template: "%s | TinVPN",
  },
  description:
    "Личный VPN на собственных серверах. WireGuard и Xray VLESS Reality. Без регистрации на сайте — ключи выдаются через Telegram.",
  keywords: [
    "VPN",
    "WireGuard",
    "VLESS",
    "Reality",
    "Xray",
    "обход блокировок",
    "Telegram бот",
  ],
  openGraph: {
    title: "TinVPN — свой VPN без логов",
    description:
      "WireGuard и Xray VLESS Reality на собственных серверах. Без регистрации, без логов, без обещаний.",
    url: "https://tinvpn.ru",
    siteName: "TinVPN",
    locale: "ru_RU",
    type: "website",
  },
  twitter: {
    card: "summary_large_image",
    title: "TinVPN — свой VPN без логов",
    description:
      "WireGuard и Xray VLESS Reality на собственных серверах. Без регистрации, без логов, без обещаний.",
  },
  alternates: {
    canonical: "https://tinvpn.ru",
  },
  robots: {
    index: true,
    follow: true,
  },
  icons: {
    icon: "/icon.svg",
  },
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="ru" className="dark">
      <head>
        <link rel="icon" type="image/svg+xml" href="/icon.svg" />
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link
          rel="preconnect"
          href="https://fonts.gstatic.com"
          crossOrigin="anonymous"
        />
        <link
          href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500;600;700&display=swap"
          rel="stylesheet"
        />
      </head>
      <body className="min-h-full flex flex-col bg-background text-text font-sans antialiased">
        <Header />
        <main className="flex-1">{children}</main>
        <Footer />
      </body>
    </html>
  );
}
