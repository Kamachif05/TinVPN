# TinVPN Landing

Сайт-визитка для VPN-сервиса TinVPN.

## Стек

- Next.js 14 (App Router)
- TypeScript
- Tailwind CSS v3
- Framer Motion (анимации)
- Lucide React (иконки)

## Архитектура

- `/app/page.tsx` — главная (лендинг со всеми секциями)
- `/app/pricing/` — страница тарифов
- `/app/faq/` — FAQ
- `/app/privacy/` — политика конфиденциальности
- `/app/terms/` — публичная оферта
- `/app/api/telegram-redirect/route.ts` — редирект на бота с UTM
- `/lib/config.ts` — единый конфиг: бренд, Telegram, биллинг, тарифы, протоколы
- `/content/` — контентные массивы (FAQ, фичи)
- `/components/sections/` — секции лендинга

## Конфигурация

Основные параметры в **`lib/config.ts`**:

- `telegram.botUrl` — ссылка на бота выдачи ключей
- `telegram.supportUrl` — ссылка на поддержку
- `billing.enabled` — `true` включает биллинг, CTA ведут на `/checkout/:id`
- `plans` — тарифы с ценами и фичами
- `protocols` — протоколы и клиенты

## Запуск

```bash
npm install      # установка зависимостей
npm run dev      # локальная разработка (http://localhost:3000)
npm run build    # сборка production
```

## Деплой

**Vercel** — подключи репозиторий и нажми Deploy. API-роут `/api/telegram-redirect` будет работать из коробки.

**Статический экспорт** для Nginx/VPS:

1. В `next.config.js` раскомментируй `output: "export"`
2. Удали или закомментируй `/app/api/telegram-redirect/route.ts` (API-роуты не поддерживаются при static export)
3. Замени редирект-ссылки `/api/telegram-redirect` на прямые ссылки или настрой rewrite на Nginx
4. Выполни `npm run build`
5. Содержимое папки `out/` — статический сайт

## Готово

Проект работает с Next.js 14 + Tailwind v3. Все секции лендинга, страницы и редирект настроены.
