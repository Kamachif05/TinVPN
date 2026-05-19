export interface Feature {
  title: string;
  description: string;
  icon: string; // lucide icon name
}

export const features: Feature[] = [
  {
    title: "Свои серверы",
    description:
      "Не перепродажа чужого трафика и не oversell. Аппаратные ресурсы серверов принадлежат владельцу сервиса.",
    icon: "Server",
  },
  {
    title: "Два протокола на выбор",
    description:
      "WireGuard для максимальной скорости. Xray VLESS Reality для обхода DPI и глубокой инспекции трафика.",
    icon: "Network",
  },
  {
    title: "Без логов, без сбора данных",
    description:
      "Логирование соединений отключено на уровне демонов. Мы не видим, куда вы ходите и что скачиваете.",
    icon: "EyeOff",
  },
  {
    title: "Поддержка всех платформ",
    description:
      "iOS, Android, Windows, macOS, Linux и роутеры с OpenWrt. QR-коды для мобильных, конфиги для десктопа.",
    icon: "MonitorSmartphone",
  },
];
