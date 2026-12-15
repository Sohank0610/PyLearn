import type { Metadata, Viewport } from "next";
import { Bricolage_Grotesque, DM_Sans, JetBrains_Mono } from "next/font/google";
import "./globals.css";
import { cn } from "@/lib/utils";
import { SITE, THEME_COLOR } from "@/lib/design";
import { ThemeProvider } from "@/components/layout/ThemeProvider";
import { TooltipProvider } from "@/components/ui/tooltip";
import { Toaster } from "@/components/ui/sonner";
import { OfflineBanner } from "@/components/layout/OfflineBanner";

const dmSans = DM_Sans({ subsets: ["latin"], variable: "--font-dm-sans", display: "swap" });
// display font for headings (often the LCP element): "optional" paints immediately with the
// size-matched fallback instead of waiting for the download; cached visits use Bricolage
const bricolage = Bricolage_Grotesque({
  subsets: ["latin"],
  weight: ["700", "800"],
  variable: "--font-bricolage",
  display: "optional",
});
// code font: only code blocks use it, so it isn't preloaded on every page
const jetbrains = JetBrains_Mono({ subsets: ["latin"], variable: "--font-jetbrains", display: "swap", preload: false });

export const metadata: Metadata = {
  metadataBase: new URL(SITE.url),
  title: { default: "PyLearn: learn Python by running it", template: "%s · PyLearn" },
  description: SITE.description,
  applicationName: "PyLearn",
  keywords: ["Python", "learn Python", "BCA", "BSc", "Python interview questions", "Pyodide", "AI tutor"],
  openGraph: {
    type: "website",
    siteName: "PyLearn",
    url: SITE.url,
    title: "PyLearn: learn Python by running it",
    description: SITE.description,
    locale: "en_IN",
  },
  twitter: { card: "summary_large_image", title: "PyLearn: learn Python by running it", description: SITE.description },
};

export const viewport: Viewport = {
  themeColor: [
    { media: "(prefers-color-scheme: light)", color: THEME_COLOR.light },
    { media: "(prefers-color-scheme: dark)", color: THEME_COLOR.dark },
  ],
};

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html
      lang="en"
      suppressHydrationWarning
      className={cn("h-full", dmSans.variable, bricolage.variable, jetbrains.variable)}
    >
      <body className="flex min-h-full flex-col">
        <a
          href="#main"
          className="ink sr-only z-50 rounded-lg bg-highlight px-4 py-2 font-bold text-on-accent focus:not-sr-only focus:fixed focus:top-3 focus:left-3"
        >
          Skip to content
        </a>
        <ThemeProvider attribute="class" defaultTheme="system" enableSystem disableTransitionOnChange>
          <TooltipProvider>
            <OfflineBanner />
            {children}
            <Toaster />
          </TooltipProvider>
        </ThemeProvider>
      </body>
    </html>
  );
}
