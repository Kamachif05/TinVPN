import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Политика конфиденциальности",
  description: "Как TinVPN обрабатывает данные пользователей.",
};

export default function PrivacyPage() {
  return (
    <div className="mx-auto max-w-3xl px-4 py-16 lg:px-8">
      <h1 className="text-3xl font-bold tracking-tight text-white">
        Политика конфиденциальности
      </h1>
      <p className="mt-2 text-sm text-text-muted">
        Последнее обновление: {new Date().toLocaleDateString("ru-RU")}
      </p>

      <div className="mt-10 space-y-8 text-sm leading-relaxed text-text-muted">
        <div>
          <h2 className="text-lg font-semibold text-white">1. Собираемые данные</h2>
          <p className="mt-2">
            Мы не собираем и не храним логи ваших соединений. На VPN-серверах
            отключено журналирование трафика, IP-адресов назначения и времени
            сессий. Единственное, что фиксируется — технический идентификатор
            ключа для контроля срока действия и количества устройств.
          </p>
        </div>

        <div>
          <h2 className="text-lg font-semibold text-white">2. Telegram-бот</h2>
          <p className="mt-2">
            Взаимодействие происходит через официальный Telegram API. Мы
            получаем только публичный username и chat_id, необходимые для отправки
            ключей и QR-кодов. Мы не запрашиваем номер телефона, email или
            паспортные данные.
          </p>
        </div>

        <div>
          <h2 className="text-lg font-semibold text-white">3. Cookies и аналитика</h2>
          <p className="mt-2">
            Сайт не использует сторонние аналитические скрипты. Мы можем
            подключить лёгкую аналитику (Plausible или Umami) в будущем — без
            cookies и без передачи данных рекламным сетям. Любые изменения будут
            отражены в этой политике.
          </p>
        </div>

        <div>
          <h2 className="text-lg font-semibold text-white">4. Передача данных третьим лицам</h2>
          <p className="mt-2">
            Мы не передаём персональные данные третьим лицам. Единственное
            исключение — если это потребуется по действующему законодательству
            РФ (ст. 10.1 ФЗ «О связи»).
          </p>
        </div>

        <div>
          <h2 className="text-lg font-semibold text-white">5. Контакты</h2>
          <p className="mt-2">
            По вопросам конфиденциальности обращайтесь в Telegram:
            @TinVPN_support.
          </p>
        </div>
      </div>
    </div>
  );
}
