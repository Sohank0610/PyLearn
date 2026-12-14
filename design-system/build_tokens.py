"""
Build design-tokens.json for the PyLearn Memphis design system.

Three layers (ui-ux-pro-max design-system convention):
  primitive  raw values      -> --primitive-*
  semantic   purpose aliases -> --color-*, --font-*, --shadow-* ...
  component  per component   -> --button-*, --card-* ...
Run:  python build_tokens.py   (then generate CSS with generate-tokens.cjs, see README)
"""
import json
from pathlib import Path


def t(value, kind):
    return {"$value": value, "$type": kind}


def ref(path):
    return "{" + path + "}"


C = lambda v: t(v, "color")
DIM = lambda v: t(v, "dimension")

primitive = {
    "color": {
        "cream":   {"50": C("#fbf8f1"), "100": C("#f5efe2"), "200": C("#ebe2cf")},
        "ink":     {"900": C("#17140d"), "700": C("#4a4438"), "500": C("#7a7262"), "300": C("#c9c0ab")},
        "teal":    {"100": C("#c9f2ed"), "500": C("#12b3a4"), "800": C("#0b6b62")},
        "coral":   {"100": C("#ffd9d8"), "300": C("#ff8a87"), "500": C("#ff5b57"), "800": C("#a3201c")},
        "mustard": {"100": C("#ffe7a3"), "500": C("#ffc531")},
        "violet":  {"300": C("#a49bf0"), "500": C("#6b5be6"), "700": C("#4a3bc4")},
        "sky":     {"300": C("#7cc4ff"), "500": C("#3aa0ff")},
        "mint":    {"300": C("#5fe0d3")},
        "white": C("#ffffff"),
        "night":   {"900": C("#1d1a12"), "800": C("#2a261b"), "700": C("#3a3427")},
        "dusk":    {"red": C("#4a1d1b"), "teal": C("#123b37"), "gold": C("#4a3a10")},
    },
    "font": {
        "display": t("'Bricolage Grotesque', 'DM Sans', system-ui, sans-serif", "fontFamily"),
        "body": t("'DM Sans', system-ui, sans-serif", "fontFamily"),
        "mono": t("'JetBrains Mono', ui-monospace, Consolas, monospace", "fontFamily"),
    },
    "fontWeight": {"regular": t("400", "fontWeight"), "medium": t("500", "fontWeight"),
                   "bold": t("700", "fontWeight"), "black": t("800", "fontWeight")},
    "fontSize": {k: DIM(v) for k, v in {
        "xs": "0.75rem", "sm": "0.875rem", "base": "1rem", "md": "1.0625rem", "lg": "1.1875rem",
        "xl": "1.5rem", "2xl": "1.875rem", "3xl": "2.875rem", "4xl": "3.25rem", "5xl": "4.75rem"}.items()},
    "lineHeight": {"tight": t("0.98", "number"), "snug": t("1.15", "number"),
                   "normal": t("1.5", "number"), "relaxed": t("1.65", "number")},
    "tracking": {"display": DIM("-0.03em"), "label": DIM("0.08em"), "none": DIM("0")},
    "spacing": {k: DIM(v) for k, v in {
        "0": "0", "1": "0.25rem", "2": "0.5rem", "3": "0.75rem", "4": "1rem", "5": "1.25rem", "6": "1.5rem",
        "7": "1.75rem", "8": "2rem", "10": "2.5rem", "12": "3rem", "14": "3.5rem", "20": "5rem", "28": "7rem"}.items()},
    "radius": {k: DIM(v) for k, v in {"sm": "6px", "md": "12px", "lg": "14px", "xl": "18px", "2xl": "22px", "full": "999px"}.items()},
    "border": {"hairline": DIM("2px"), "thick": DIM("3px")},
    "offset": {"sm": DIM("3px"), "md": DIM("5px"), "lg": DIM("8px")},
    "duration": {"fast": t("150ms", "duration"), "panel": t("250ms", "duration"),
                 "bob": t("5s", "duration"), "drift": t("9s", "duration"), "spin": t("26s", "duration")},
}

P = "primitive."
semantic = {
    "color": {
        "background": C(ref(P + "color.cream.100")),
        "surface": C(ref(P + "color.white")),
        "surface-sunken": C(ref(P + "color.cream.100")),
        "foreground": C(ref(P + "color.ink.900")),
        "muted-foreground": C(ref(P + "color.ink.700")),
        "outline": C(ref(P + "color.ink.900")),
        "shadow": C(ref(P + "color.ink.900")),
        "primary": C(ref(P + "color.coral.500")),
        "primary-foreground": C(ref(P + "color.ink.900")),
        "secondary": C(ref(P + "color.white")),
        "secondary-foreground": C(ref(P + "color.ink.900")),
        "accent": C(ref(P + "color.teal.500")),
        "accent-foreground": C(ref(P + "color.ink.900")),
        "highlight": C(ref(P + "color.mustard.500")),
        "highlight-foreground": C(ref(P + "color.ink.900")),
        "on-accent": C(ref(P + "color.ink.900")),
        "veda": C(ref(P + "color.violet.500")),
        "veda-foreground": C(ref(P + "color.white")),
        "success": C(ref(P + "color.teal.500")),
        "success-text": C(ref(P + "color.teal.800")),
        "success-soft": C(ref(P + "color.teal.100")),
        "danger": C(ref(P + "color.coral.500")),
        "danger-text": C(ref(P + "color.coral.800")),
        "danger-soft": C(ref(P + "color.coral.100")),
        "warning": C(ref(P + "color.mustard.500")),
        "warning-soft": C(ref(P + "color.mustard.100")),
        "focus": C(ref(P + "color.violet.500")),
        "code-bg": C(ref(P + "color.ink.900")),
        "code-fg": C(ref(P + "color.cream.100")),
        "code-keyword": C(ref(P + "color.coral.300")),
        "code-function": C(ref(P + "color.sky.300")),
        "code-string": C(ref(P + "color.mint.300")),
        "code-number": C(ref(P + "color.mustard.500")),
        "code-comment": C(ref(P + "color.ink.300")),
        "unit-1": C(ref(P + "color.violet.500")),
        "unit-2": C(ref(P + "color.teal.500")),
        "unit-3": C(ref(P + "color.coral.500")),
        "unit-4": C(ref(P + "color.mustard.500")),
        "unit-5": C(ref(P + "color.sky.500")),
    },
    "font": {"display": t(ref(P + "font.display"), "fontFamily"), "body": t(ref(P + "font.body"), "fontFamily"),
             "mono": t(ref(P + "font.mono"), "fontFamily")},
    "text": {
        "hero": DIM(ref(P + "fontSize.5xl")), "hero-mobile": DIM(ref(P + "fontSize.4xl")),
        "h1": DIM(ref(P + "fontSize.4xl")), "h2": DIM(ref(P + "fontSize.3xl")), "h3": DIM(ref(P + "fontSize.xl")),
        "lead": DIM(ref(P + "fontSize.lg")), "body": DIM(ref(P + "fontSize.base")),
        "label": DIM(ref(P + "fontSize.sm")), "caption": DIM(ref(P + "fontSize.xs")),
    },
    "shadow": {
        "lg": t("8px 8px 0 var(--color-shadow)", "shadow"),
        "md": t("5px 5px 0 var(--color-shadow)", "shadow"),
        "sm": t("3px 3px 0 var(--color-shadow)", "shadow"),
        "none": t("none", "shadow"),
    },
    "stroke": {"default": DIM(ref(P + "border.thick")), "fine": DIM(ref(P + "border.hairline"))},
    "motion": {"press": t("translate(2px, 2px)", "transform"), "fast": t(ref(P + "duration.fast"), "duration"),
               "panel": t(ref(P + "duration.panel"), "duration")},
}

S = "semantic."


def sv(path):
    """Point a component token at a semantic CSS variable so .dark overrides cascade."""
    return "var(--" + path.replace(".", "-") + ")"


component = {
    "button": {
        "bg": C(sv("color.primary")), "fg": C(sv("color.primary-foreground")),
        "secondary-bg": C(sv("color.secondary")), "accent-bg": C(sv("color.accent")),
        "veda-bg": C(sv("color.veda")), "veda-fg": C(sv("color.veda-foreground")),
        "border": DIM(sv("stroke.default")), "radius": DIM(ref(P + "radius.lg")),
        "height": DIM("48px"), "height-lg": DIM("58px"), "padding-x": DIM(ref(P + "spacing.6")),
        "font-size": DIM(ref(P + "fontSize.base")), "shadow": t("5px 5px 0 var(--color-shadow)", "shadow"),
        "shadow-lg": t("8px 8px 0 var(--color-shadow)", "shadow"), "shadow-hover": t("3px 3px 0 var(--color-shadow)", "shadow"),
    },
    "card": {"bg": C(sv("color.surface")), "border": DIM(sv("stroke.default")),
             "radius": DIM(ref(P + "radius.2xl")), "padding": DIM(ref(P + "spacing.8")),
             "shadow": t("8px 8px 0 var(--color-shadow)", "shadow")},
    "pill": {"radius": DIM(ref(P + "radius.full")), "font-size": DIM(ref(P + "fontSize.xs")),
             "tracking": DIM(ref(P + "tracking.label")), "shadow": t("4px 4px 0 var(--color-shadow)", "shadow")},
    "input": {"bg": C(sv("color.surface")), "border": DIM(sv("stroke.default")), "radius": DIM(ref(P + "radius.md")),
              "height": DIM("50px"), "focus-shadow": t("4px 4px 0 var(--color-focus)", "shadow")},
    "nav-item": {"active-bg": C(sv("color.highlight")), "radius": DIM(ref(P + "radius.md")), "height": DIM("46px")},
    "sidebar": {"width": DIM("248px")},
    "marker": {"height": DIM("26px"), "rotate": t("-1.5deg", "angle"),
               "warm": C(sv("color.highlight")), "cool": C(sv("color.accent"))},
    "chat": {"user-bg": C(sv("color.highlight")), "bot-bg": C(sv("color.surface")),
             "avatar-bg": C(sv("color.veda")), "radius": DIM(ref(P + "radius.xl"))},
    "code": {"bg": C(sv("color.code-bg")), "fg": C(sv("color.code-fg")), "radius": DIM(ref(P + "radius.lg")),
             "font-size": DIM(ref(P + "fontSize.sm"))},
    "confetti": {"stroke": DIM("4px"), "drift": t(ref(P + "duration.drift"), "duration"),
                 "spin": t(ref(P + "duration.spin"), "duration"), "bob": t(ref(P + "duration.bob"), "duration")},
}

dark = {"semantic": {"color": {
    "background": C(ref(P + "color.night.900")),
    "surface": C(ref(P + "color.night.800")),
    "surface-sunken": C(ref(P + "color.night.700")),
    "foreground": C(ref(P + "color.cream.100")),
    "muted-foreground": C(ref(P + "color.ink.300")),
    "outline": C(ref(P + "color.cream.100")),
    "shadow": C(ref(P + "color.cream.100")),
    "secondary": C(ref(P + "color.night.800")),
    "secondary-foreground": C(ref(P + "color.cream.100")),
    "success-text": C(ref(P + "color.mint.300")),
    "danger-text": C(ref(P + "color.coral.300")),
    "veda": C(ref(P + "color.violet.700")),
    "danger-soft": C(ref(P + "color.dusk.red")),
    "success-soft": C(ref(P + "color.dusk.teal")),
    "warning-soft": C(ref(P + "color.dusk.gold")),
}}}

tokens = {"$schema": "https://design-tokens.org/schema.json",
          "$description": "PyLearn Memphis design system: cream ground, 3px ink outlines, hard offset shadows, flat accents.",
          "primitive": primitive, "semantic": semantic, "component": component, "dark": dark}

out = Path(__file__).with_name("design-tokens.json")
out.write_text(json.dumps(tokens, indent=2, ensure_ascii=False), encoding="utf-8")
print("wrote", out)
