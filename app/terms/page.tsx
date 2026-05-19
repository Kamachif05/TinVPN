import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Публичная оферта",
  description: "Условия использования сервиса TinVPN.",
};

export default function TermsPage() {
  return (
    <div className="mx-auto max-w-3xl px-4 py-16 lg:px-8">
      <h1 className="text-3xl font-bold tracking-tight text-white">
        Публичная оферта (черновик)
      </h1>
      <p className="mt-2 text-sm text-text-muted">
        Последнее обновление: {new Date().toLocaleDateString("ru-RU")}
      </p>

      <div className="mt-10 space-y-8 text-sm leading-relaxed text-text-muted">
        <div>
          <h2 className="text-lg font-semibold text-white">1. Общие положения</h2>
          <p className="mt-2">
            Настоящее соглашение регулирует отношения между владельцем сервиса и
            пользователем. Сервис предоставляется «как есть» без гарантий
            доступности. Используя сервис, вы подтверждаете, что достигли
            совершеннолетия в вашей юрисдикции.
          </p>
        </div>

        <div>
          <h2 className="text-lg font-semibold text-white">2. Порядок оказания услуг</h2>
          <p className="mt-2">
            Доступ к VPN-каналу предоставляется через Telegram-бота путём выдачи
            ключа или QR-кода. Срок действия ключа определяется выбранным тарифом
            или пробным периодом. Владелец сервиса вправе приостановить доступ
            в случае нарушения настоящих условий.
          </p>
        </div>

        <div>
          <h2 className="text-lg font-semibold text-white">3. Ограничения ответственности</h2>
          <p className="mt-2">
            Провайдер не несёт ответственности за доступность сторонних сервисов
            (YouTube, ChatGPT и др.), за скорость передачи данных, зависящую от
            вашего интернет-провайдера, а также за действия пользователя при
            использовании VPN. VPN не является средством совершения противоправных
            действий.
          </p>
        </div>

        <div>
          <h2 className="text-lg font-semibold text-white">4. Конфиденциальность</h2>
          <p className="mt-2">
            На серверах отключено логирование соединений. Технически сервис не
            собирает информацию о посещаемых ресурсах и объёме трафика. Подробнее
            см. в Политике конфиденциальности.
          </p>
        </div>

        <div>
          <h2 className="text-lg font-semibold text-white">5. Реквизиты</h2>
          <p className="mt-2">
            Юридическая информация и контактные данные владельца будут добавлены
            при подключении платёжной системы. По вопросам обращайтесь через
            Telegram: @TinVPN_support.
          </p>
        </div>
      </div>
    </div>
  );
}
