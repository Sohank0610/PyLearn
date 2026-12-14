import type { MetadataRoute } from "next";
import { ALL_TOPICS, topicHref } from "@/lib/syllabus";
import { SITE } from "@/lib/design";

export default function sitemap(): MetadataRoute.Sitemap {
  return [
    { url: SITE.url, changeFrequency: "weekly", priority: 1 },
    { url: `${SITE.url}/learn`, changeFrequency: "weekly", priority: 0.9 },
    ...ALL_TOPICS.map((t) => ({ url: `${SITE.url}${topicHref(t)}`, changeFrequency: "monthly" as const, priority: 0.7 })),
  ];
}
