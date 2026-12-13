"""Arrange LeetHub problem folders into topic-wise category folders and
write a sheet-style progress section at the top of README.md.

LeetHub v2 pushes each accepted problem to the repo root as NNNN-slug/ and keeps a
"LeetCode Topics" section in README.md. On every run this script:
  1. moves each problem folder into its category folder (core sheet list first,
     then the problem's LeetCode topic tags, else Others),
  2. fixes LeetHub's README links to point at the moved folders,
  3. writes the progress sheet between the PROGRESS markers.
It is safe to run again and again.
"""
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sheet import SHEET, OTHERS, TOPIC_PRIORITY  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
README = ROOT / "README.md"
START, END = "<!-- PROGRESS:START -->", "<!-- PROGRESS:END -->"
PROBLEM = re.compile(r"^(\d{4})-([a-z0-9-]+)$")

CATEGORY_DIRS = [c[0] for c in SHEET] + [OTHERS[0]]
CATEGORY_NAME = {c[0]: c[1] for c in SHEET} | {OTHERS[0]: OTHERS[1]}
SLUG_TO_CAT = {slug: cat for cat, _, slugs in SHEET for slug in slugs}


def find_problems():
    """Map folder name -> list of current locations (root and/or category folders)."""
    found = {}
    for parent in [ROOT] + [ROOT / c for c in CATEGORY_DIRS]:
        if not parent.is_dir():
            continue
        for d in parent.iterdir():
            if d.is_dir() and PROBLEM.match(d.name):
                found.setdefault(d.name, []).append(d)
    return found


def leethub_topics(text):
    """Folder name -> set of LeetCode topics, read from LeetHub's README section."""
    lines = text.splitlines()
    start = next((i for i, l in enumerate(lines) if re.match(r"^#+\s*LeetCode Topics", l)), None)
    if start is None:
        return {}
    topics, current = {}, None
    for line in lines[start + 1:]:
        h = re.match(r"^#+\s*(.+?)\s*$", line)
        if h:
            current = h.group(1)
        elif current and line.strip().startswith("|"):
            for name in re.findall(r"\[(\d{4}-[a-z0-9-]+)\]", line):
                topics.setdefault(name, set()).add(current)
    return topics


def pick_category(name, topics):
    slug = PROBLEM.match(name).group(2)
    if slug in SLUG_TO_CAT:
        return SLUG_TO_CAT[slug]
    tags = topics.get(name, set())
    for tag, cat in TOPIC_PRIORITY:
        if tag in tags:
            return cat
    return OTHERS[0]


def merge_into(src, dst):
    """Move src folder to dst; if dst exists, newer files from src overwrite."""
    if not dst.exists():
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(src), str(dst))
        return
    for f in src.rglob("*"):
        if f.is_file():
            target = dst / f.relative_to(src)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, target)
    shutil.rmtree(src)


def arrange(topics):
    """Put every problem in its category folder. Returns folder name -> category."""
    placed = {}
    for name, locations in find_problems().items():
        cat = pick_category(name, topics)
        dst = ROOT / cat / name
        # Older copies (category folders) first, the fresh root copy last so it wins.
        for src in sorted(locations, key=lambda p: p.parent == ROOT):
            if src != dst:
                merge_into(src, dst)
        placed[name] = cat
    for c in CATEGORY_DIRS:  # drop category folders left empty
        p = ROOT / c
        if p.is_dir() and not any(p.iterdir()):
            p.rmdir()
    return placed


def fix_links(text, placed):
    """Point LeetHub's /tree/<branch>/NNNN-slug links at the category folders."""
    def repl(m):
        name = m.group(3)
        return f"{m.group(1)}{placed[name]}/{name}" if name in placed else m.group(0)
    return re.sub(r"(/(?:tree|blob)/[^/\s)]+/)((?:[^/\s)]+/)?)(\d{4}-[a-z0-9-]+)", repl, text)


def problem_info(folder):
    """(title, difficulty) from LeetHub's problem README."""
    readme = folder / "README.md"
    title, diff = None, None
    if readme.exists():
        t = readme.read_text(encoding="utf-8", errors="ignore")
        m = re.search(r"<h2>\s*<a[^>]*>(.*?)</a>\s*</h2>", t, re.S)
        title = re.sub(r"<[^>]+>", "", m.group(1)).strip() if m else None
        d = re.search(r"<h3>\s*(Easy|Medium|Hard)\s*</h3>", t)
        diff = d.group(1) if d else None
    return title, diff


def slug_title(slug):
    return " ".join(w.capitalize() for w in slug.split("-"))


def build_block(placed):
    by_cat = {}
    diff_count = {"Easy": 0, "Medium": 0, "Hard": 0}
    for name, cat in placed.items():
        title, diff = problem_info(ROOT / cat / name)
        if diff:
            diff_count[diff] += 1
        by_cat.setdefault(cat, {})[PROBLEM.match(name).group(2)] = (name, title, diff)

    solved_150 = sum(1 for n in placed if PROBLEM.match(n).group(2) in SLUG_TO_CAT)
    out = [START, "## 📊 Progress", "",
           f"**Total solved: {len(placed)}** &nbsp;|&nbsp; "
           f"🟢 Easy {diff_count['Easy']} &nbsp; 🟡 Medium {diff_count['Medium']} "
           f"&nbsp; 🔴 Hard {diff_count['Hard']}", "",
           f"**Core sheet: {solved_150}/150**", "",
           "| # | Topic | Solved | Progress |", "| --- | --- | --- | --- |"]

    rows, sections = [], []
    for i, (cat, name, slugs) in enumerate(SHEET, 1):
        mine = by_cat.get(cat, {})
        done = sum(1 for s in slugs if s in mine)
        extra = [s for s in mine if s not in slugs]
        filled = round(10 * done / len(slugs))
        bar = "█" * filled + "░" * (10 - filled)
        extra_note = f" (+{len(extra)} extra)" if extra else ""
        rows.append(f"| {i} | [{name}](./{cat}) | {done}/{len(slugs)}{extra_note} | `{bar}` |")

        sec = [f"### {name} — {done}/{len(slugs)}", "", "| | Problem | Difficulty |",
               "| --- | --- | --- |"]
        for s in slugs:
            if s in mine:
                folder, title, diff = mine[s]
                sec.append(f"| ✅ | [{title or slug_title(s)}](./{cat}/{folder}) | {diff or ''} |")
            else:
                sec.append(f"| ⬜ | [{slug_title(s)}](https://leetcode.com/problems/{s}/) | |")
        for s in sorted(extra):
            folder, title, diff = mine[s]
            sec.append(f"| ⭐ | [{title or slug_title(s)}](./{cat}/{folder}) | {diff or ''} |")
        sections.append("\n".join(sec))

    others = by_cat.get(OTHERS[0], {})
    if others:
        rows.append(f"| – | [Others](./{OTHERS[0]}) | {len(others)} | |")
        sec = ["### Others", "", "| | Problem | Difficulty |", "| --- | --- | --- |"]
        for s, (folder, title, diff) in sorted(others.items()):
            sec.append(f"| ⭐ | [{title or slug_title(s)}](./{OTHERS[0]}/{folder}) | {diff or ''} |")
        sections.append("\n".join(sec))

    out += rows
    out += ["", "✅ solved &nbsp; ⬜ not yet &nbsp; ⭐ extra problem (outside the core sheet)", ""]
    out += ["<details><summary><b>Full sheet</b></summary>", ""]
    out += ["\n\n".join(sections), "", "</details>", "", "_Auto-updated on every push._", END]
    return "\n".join(out)


def main():
    text = README.read_text(encoding="utf-8") if README.exists() else "# DSA-Daily\n"
    placed = arrange(leethub_topics(text))
    text = fix_links(text, placed)
    block = build_block(placed)

    if START in text and END in text:
        new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, text, flags=re.S)
    else:
        m = re.search(r"^#+\s*LeetCode Topics", text, flags=re.M)
        new = (text[:m.start()] + block + "\n\n" + text[m.start():]) if m \
            else text.rstrip() + "\n\n" + block + "\n"
    README.write_text(new, encoding="utf-8")
    print(f"Arranged {len(placed)} problems")


if __name__ == "__main__":
    main()
