/** @type {import('tailwindcss').Config} */
module.exports = {
  mode: "jit",
  content: [
    "./app/**/*.{js,ts,jsx,tsx,mdx}",
    "./components/**/*.{js,ts,jsx,tsx,mdx}",
    "./lib/**/*.{js,ts,jsx,tsx,mdx}",
    "./content/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  darkMode: "class",
  theme: {
    extend: {
      colors: {
        background: "#0A0B0F",
        surface: "#12141B",
        border: "rgba(255,255,255,0.06)",
        accent: {
          DEFAULT: "#22D3EE",
          hover: "#06B6D4",
        },
        secondary: {
          DEFAULT: "#A78BFA",
          hover: "#8B5CF6",
        },
        text: {
          DEFAULT: "#E5E7EB",
          muted: "#9CA3AF",
        },
        success: "#10B981",
      },
      fontFamily: {
        sans: ["var(--font-inter)", "system-ui", "sans-serif"],
        mono: ["var(--font-jetbrains)", "monospace"],
      },
      borderRadius: {
        card: "16px",
        button: "12px",
      },
      boxShadow: {
        glow: "0 0 20px rgba(34, 211, 238, 0.15)",
        "glow-strong": "0 0 30px rgba(34, 211, 238, 0.25)",
      },
    },
  },
  plugins: [],
};
