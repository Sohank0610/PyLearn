"""
Build every topic (or the named ones): python content-src/build_all.py [slug ...]
Topic sources live in content-src/unit_N/<slug_with_underscores>.py and define TOPIC.
Also checks that no practice/interview question or coding id repeats across topics.
"""
import importlib.util
import os
import re
import sys
from pathlib import Path

os.environ.setdefault("MPLBACKEND", "Agg")   # plt.show() must never open a window during a build

sys.path.insert(0, str(Path(__file__).parent))
from _build import ROOT, ContentError, build  # noqa: E402

SRC = Path(__file__).parent


def syllabus():
    """Read order, slug, title and sub-points from lib/syllabus.ts (the single source of truth)."""
    text = (ROOT / "lib" / "syllabus.ts").read_text(encoding="utf-8")
    rows = re.findall(r'\["([a-z0-9-]+)", "((?:[^"\\]|\\.)*)", \[(.*?)\], ([\d.]+)', text)
    out = {}
    for i, (slug, title, subs, hours) in enumerate(rows, 1):
        out[slug] = dict(order=i, title=title.replace('\\"', '"'), subPoints=re.findall(r'"((?:[^"\\]|\\.)*)"', subs), hours=float(hours))
    return out


def load(path: Path) -> dict:
    spec = importlib.util.spec_from_file_location(path.stem, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.TOPIC


def main():
    syl = syllabus()
    wanted = set(sys.argv[1:])
    sources = sorted(SRC.glob("unit_*/*.py"))
    built, failed = [], []
    seen_q: dict[str, str] = {}
    seen_id: dict[str, str] = {}
    for src in sources:
        slug = src.stem.replace("_", "-")
        if wanted and slug not in wanted:
            continue
        info = syl[slug]
        t = load(src)
        t.setdefault("id", slug)
        t.setdefault("title", info["title"])
        t.setdefault("subPoints", info["subPoints"])
        hrs = info["hours"]
        t.setdefault("hours", int(hrs) if hrs.is_integer() else hrs)
        try:
            data = build(t, order=info["order"], sub_points=info["subPoints"])
        except ContentError as e:
            failed.append(str(e))
            print(f"FAIL  {slug}")
            continue
        # a question "repeats" when its text and its code are the same ("What is printed?" with new code is fine)
        for q in [p["q"] + "\n" + p.get("code", "") for p in data["practice"]] + [q["q"] for q in data["interview"]]:
            key = re.sub(r"\W+", " ", q.lower()).strip()
            if key in seen_q and seen_q[key] != slug:
                failed.append(f"{slug}: question repeats {seen_q[key]}: {q}")
            seen_q[key] = slug
        for c in data["coding"]:
            if c["id"] in seen_id:
                failed.append(f"{slug}: coding id {c['id']} repeats {seen_id[c['id']]}")
            seen_id[c["id"]] = slug
        built.append(slug)
        print(f"OK    {slug}")
    print(f"\n{len(built)} built, {len(failed)} failed")
    for f in failed:
        print("\n" + f)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
