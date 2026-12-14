import type { MetadataRoute } from "next";
import { SITE } from "@/lib/design";

export default function robots(): MetadataRoute.Robots {
  return {
    rules: {
      userAgent: "*",
      allow: ["/", "/learn"],
      disallow: ["/api/", "/dashboard", "/veda", "/profile", "/teacher"],
    },
    sitemap: `${SITE.url}/sitemap.xml`,
  };
}
