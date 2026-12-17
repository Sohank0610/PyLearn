/**
 * Deploy-time settings. Set the GITHUB_REPO env var ("owner/repo") once the project is on GitHub, and
 * every "Open in Colab" link (python-programs/unit-5/*.ipynb) points at that repository.
 * next.config.ts inlines it at build time, so client components can read it too.
 */
export const GITHUB_REPO = process.env.GITHUB_REPO || "vahilekumud2020-pixel/PyLearn";
export const GITHUB_BRANCH = process.env.GITHUB_BRANCH || "main";

/** Turns a content `colab` value (repo path or full URL) into a Colab link. */
export function colabUrl(colab: string): string {
  if (colab.startsWith("https://")) return colab;
  return `https://colab.research.google.com/github/${GITHUB_REPO}/blob/${GITHUB_BRANCH}/${colab}`;
}
