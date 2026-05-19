export const config = {
  brand: {
    name: "TinVPN",
    domain: "tinvpn.ru",
  },
  telegram: {
    botUrl: "https://t.me/TinVPNbot",
    supportUrl: "https://t.me/TinVPN_support",
  },
  billing: {
    enabled: false,
    provider: null as null | "yookassa" | "cryptobot" | "tribute",
    currency: "RUB",
  },
  plans: [
    {
      id: "trial",
      name: "Триал",
      price: 0,
      period: "3 дня",
      features: [
        "1 ключ",
        "Оба протокола",
        "До 3 устройств",
        "Поддержка в Telegram",
      ],
      ctaLabel: "Получить в боте",
      highlighted: false,
    },
    {
      id: "month",
      name: "Месяц",
      price: 199,
      period: "мес",
      features: [
        "1 ключ",
        "Оба протокола",
        "До 5 устройств",
        "Поддержка в Telegram",
        "Приоритетная скорость",
      ],
      ctaLabel: "Получить в боте",
      highlighted: true,
    },
    {
      id: "year",
      name: "Год",
      price: 1490,
      period: "год",
      features: [
        "1 ключ",
        "Оба протокола",
        "До 5 устройств",
        "Поддержка в Telegram",
        "Приоритетная скорость",
        "Экономия 30%",
      ],
      ctaLabel: "Получить в боте",
      highlighted: false,
    },
  ],
  protocols: [
    {
      id: "wireguard",
      name: "WireGuard",
      tagline:
        "Максимальная скорость с минимальными накладными расходами. ChaCha20-Poly1305. Идеален, когда DPI не мешает.",
      clients: ["WireGuard (официальный)", "AmneziaWG"],
    },
    {
      id: "vless",
      name: "Xray VLESS Reality",
      tagline:
        "Маскировка под TLS 1.3. Устойчив к активному DPI и блокировкам. Рекомендуется для РФ.",
      clients: ["Hiddify", "v2rayN", "v2rayNG", "Streisand", "FoXray"],
    },
  ],
};
