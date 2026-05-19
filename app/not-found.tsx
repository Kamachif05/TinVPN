import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "404 — Страница не найдена",
  robots: {
    index: false,
    follow: false,
  },
};

export default function NotFound() {
  return (
    <div className="mx-auto flex max-w-7xl flex-1 flex-col items-center justify-center px-4 py-24 text-center">
      <h1 className="text-6xl font-bold tracking-tight text-white">404</h1>
      <p className="mt-4 text-lg text-text-muted">
        Страница не найдена. Возможно, она была перемещена или удалена.
      </p>
    </div>
  );
}
