import { NextResponse } from "next/server";
import { config } from "@/lib/config";

export function GET(req: Request) {
  const { searchParams } = new URL(req.url);
  const source = searchParams.get("source") || "unknown";
  const target = searchParams.get("target") || "bot";
  const plan = searchParams.get("plan");

  let url = config.telegram.botUrl;
  if (target === "support") {
    url = config.telegram.supportUrl;
  }

  const params = new URLSearchParams();
  params.set("utm_source", source);
  params.set("utm_medium", "site");
  if (plan) {
    params.set("start", `plan_${plan}`);
  }

  return NextResponse.redirect(`${url}?${params.toString()}`, 307);
}
