import type { Metadata } from "next";
import { Inter, JetBrains_Mono } from "next/font/google";
import "./globals.css";
import { Header } from "@/components/sections/Header";
import { Footer } from "@/components/sections/Footer";

const inter = Inter({
  subsets: ["cyrillic", "latin"],
  variable: "--font-inter",
  display: "swap",
});

const jetbrainsMono = JetBrains_Mono({
  subsets: ["cyrillic", "latin"],
  variable: "--font-jetbrains",
  display: "swap",
});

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
    <html lang="ru" className={`dark ${inter.variable} ${jetbrainsMono.variable}`}>
      <head>
        <link rel="icon" type="image/svg+xml" href="/icon.svg" />
      </head>
      <body className="min-h-full flex flex-col bg-background text-text font-sans antialiased">
        <Header />
        <main className="flex-1">{children}</main>
        <Footer />
      </body>
    </html>
  );
}
