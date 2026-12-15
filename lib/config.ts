/**
 * Deploy-time settings. Set GITHUB_REPO once when the project is pushed to GitHub, and every
 * "Open in Colab" link (python-programs/unit-5/*.ipynb) will point at your repository.
 */
export const GITHUB_REPO = "your-github-username/pylearn";
export const GITHUB_BRANCH = "main";

/** Turns a content `colab` value (repo path or full URL) into a Colab link. */
export function colabUrl(colab: string): string {
  if (colab.startsWith("https://")) return colab;
  return `https://colab.research.google.com/github/${GITHUB_REPO}/blob/${GITHUB_BRANCH}/${colab}`;
}
