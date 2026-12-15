import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  /* config options here */
  cacheComponents: true,
  partialPrefetching: true,
  // Files read with fs at request time, which the tracer can't infer from dynamic paths.
  outputFileTracingIncludes: {
    "/programs/**": ["./python-programs/unit-*/*.py"],
    "/learn/**": ["./content/**/*.json"],
    "/opengraph-image": ["./public/brand/pylearn-mark.png"],
  },
  turbopack: {
    rules: {
      "*.css": {
        loaders: ["@tailwindcss/turbopack"],
        as: "*.css",
      },
    },
  },
};

export default nextConfig;
