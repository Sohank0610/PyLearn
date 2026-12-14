import Link from "next/link";
import { DEMO_ACCOUNTS, DEMO_PASSWORD } from "@/lib/design";
import { Button } from "@/components/ui/button";
import { SectionHeading } from "./SectionHeading";

export function DemoAccounts() {
  return (
    <section aria-labelledby="demo-title" className="mx-auto flex max-w-5xl flex-col items-center gap-8 px-4 py-24 sm:px-6">
      <SectionHeading id="demo-title" eyebrow="Demo accounts" tone="highlight" title="Pick a seat. One click in." />
      <p className="text-center text-lg text-muted-foreground">
        Every account uses the password <b className="font-mono text-foreground">{DEMO_PASSWORD}</b>. Nothing leaves your
        browser except messages to Veda.
      </p>
      <div className="ink w-full overflow-x-auto rounded-2xl bg-card shadow-hard-lg">
        <table className="w-full min-w-[560px] text-left">
          <caption className="sr-only">Demo login accounts</caption>
          <thead className="border-b-3 border-outline bg-highlight text-on-accent">
            <tr>
              <th scope="col" className="px-5 py-3 text-sm tracking-wider uppercase">Role</th>
              <th scope="col" className="px-5 py-3 text-sm tracking-wider uppercase">Email</th>
              <th scope="col" className="px-5 py-3 text-sm tracking-wider uppercase">Password</th>
              <th scope="col" className="px-5 py-3 text-sm tracking-wider uppercase">What you get</th>
            </tr>
          </thead>
          <tbody>
            {DEMO_ACCOUNTS.map((a) => (
              <tr key={a.role} className="border-b-2 border-outline last:border-b-0">
                <th scope="row" className="px-5 py-4">
                  <span className="flex items-center gap-3">
                    <span className={`ink flex size-10 items-center justify-center rounded-full font-display font-extrabold ${a.fill}`}>
                      {a.initial}
                    </span>
                    {a.role}
                  </span>
                </th>
                <td className="px-5 py-4 font-mono text-sm">{a.email}</td>
                <td className="px-5 py-4 font-mono text-sm">{DEMO_PASSWORD}</td>
                <td className="px-5 py-4 text-sm text-muted-foreground">{a.blurb}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <Button asChild size="lg" variant="teal">
        <Link href="/login">Log in instantly</Link>
      </Button>
    </section>
  );
}
