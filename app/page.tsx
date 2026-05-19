import { Hero } from "@/components/sections/Hero";
import { Features } from "@/components/sections/Features";
import { Protocols } from "@/components/sections/Protocols";
import { HowItWorks } from "@/components/sections/HowItWorks";
import { Pricing } from "@/components/sections/Pricing";
import { FAQ } from "@/components/sections/FAQ";
import { CTA } from "@/components/sections/CTA";

export default function HomePage() {
  return (
    <>
      <Hero />
      <Features />
      <Protocols />
      <HowItWorks />
      <Pricing />
      <FAQ />
      <CTA />
    </>
  );
}
