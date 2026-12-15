/**
 * Practice answer matching: trims, ignores case, ignores trailing spaces on each line,
 * and treats 'single' and "double" quotes as the same.
 */
export function normalizeAnswer(s: string): string {
  return s
    .replace(/\r\n/g, "\n")
    .split("\n")
    .map((l) => l.trimEnd())
    .join("\n")
    .trim()
    .toLowerCase()
    .replace(/'/g, '"');
}

export const answersMatch = (given: string, expected: string) => normalizeAnswer(given) === normalizeAnswer(expected);
