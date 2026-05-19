/** @type {import('next').NextConfig} */
const nextConfig = {
  // output: "export", // раскомментируй для статического экспорта (без API-роутов)
  images: {
    unoptimized: true,
  },
  trailingSlash: true,
};

module.exports = nextConfig;
