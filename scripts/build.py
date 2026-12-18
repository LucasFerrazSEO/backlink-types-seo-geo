"""Validate data/backlinks.json and write the CSV and the README tables.

Usage:
    python scripts/build.py           # validate and write
    python scripts/build.py --check   # validate and fail if anything is out of date

Standard library only. MIT license (see LICENSE-CODE).
"""

from __future__ import annotations

import csv
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "backlinks.json"
CSV_FILE = ROOT / "data" / "backlinks.csv"
READMES = {"en": ROOT / "README.md", "pt": ROOT / "README.pt-BR.md", "es": ROOT / "README.es.md"}
LANGS = ("en", "pt", "es")

HEAD = {
    "matrix": {
        "en": "| Type | Whose voice | `rel` | In SEO | In GEO |",
        "pt": "| Tipo | De quem é a voz | `rel` | Em SEO | Em GEO |",
        "es": "| Tipo | De quién es la voz | `rel` | En SEO | En GEO |",
    },
    "evidence": {
        "en": "| Study | What it found | Limit |",
        "pt": "| Estudo | O que encontrou | Limite |",
        "es": "| Estudio | Qué encontró | Límite |",
    },
    "sources": {
        "en": "| Id | Source | Publisher | Date |",
        "pt": "| Id | Fonte | Quem publica | Data |",
        "es": "| Id | Fuente | Quién publica | Fecha |",
    },
    "what": {"en": "What it is", "pt": "O que é", "es": "Qué es"},
    "rule": {"en": "Rule", "pt": "Regra", "es": "Regla"},
    "refs": {"en": "Sources", "pt": "Fontes", "es": "Fuentes"},
}


def fail(msg: str) -> None:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def check_text(where: str, obj: object) -> None:
    for lang in LANGS:
        if not isinstance(obj, dict) or not obj.get(lang):
            fail(f"{where}: missing text in {lang}")
        if "|" in obj[lang]:
            fail(f"{where}: text in {lang} contains a pipe")


def load() -> dict:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    for group in ("voices", "rels", "seo", "geo"):
        for key, label in data[group].items():
            check_text(f"{group}.{key}", label)
    ids = [s["id"] for s in data["sources"]]
    if len(ids) != len(set(ids)):
        fail("duplicate source id")
    for s in data["sources"]:
        if not s["url"].startswith("https://"):
            fail(f"{s['id']}: url must start with https://")
        if "|" in s["title"]:
            fail(f"{s['id']}: title contains a pipe")
    seen: set[str] = set()
    for t in data["types"]:
        tid = t["id"]
        if tid in seen or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", tid):
            fail(f"{tid}: duplicate or invalid id")
        seen.add(tid)
        if t["voice"] not in data["voices"] or t["seo"] not in data["seo"] or t["geo"] not in data["geo"]:
            fail(f"{tid}: voice, seo or geo not declared")
        if not t["rel"] or any(r not in data["rels"] for r in t["rel"]):
            fail(f"{tid}: rel not declared")
        if (t["voice"] == "manipulated") != (t["seo"] == "risk"):
            fail(f"{tid}: a fabricated type must have seo = risk, and only it")
        if not t["refs"] or any(r not in ids for r in t["refs"]):
            fail(f"{tid}: unknown or missing source")
        for field in ("name", "what", "rule"):
            check_text(f"{tid}.{field}", t[field])
    for e in data["evidence"]:
        if e["ref"] not in ids:
            fail(f"evidence {e['ref']}: unknown source")
        check_text(f"evidence {e['ref']}", e["finding"])
        check_text(f"evidence {e['ref']}", e["limit"])
    return data


def build_csv(data: dict) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["id", "voice", "rel", "seo", "geo", "refs"]
               + [f"{f}_{lang}" for f in ("name", "what", "rule") for lang in LANGS] + ["checked"])
    for t in data["types"]:
        w.writerow([t["id"], t["voice"], " ".join(t["rel"]), t["seo"], t["geo"], " ".join(t["refs"])]
                   + [t[f][lang] for f in ("name", "what", "rule") for lang in LANGS] + [data["checked"]])
    return buf.getvalue()


def blocks(data: dict, lang: str) -> dict[str, str]:
    src = {s["id"]: s for s in data["sources"]}
    out: dict[str, str] = {}

    def rel(t: dict) -> str:
        return ", ".join(data["rels"][r][lang] for r in t["rel"])

    rows = [HEAD["matrix"][lang], "|---|---|---|---|---|"]
    for t in data["types"]:
        rows.append(f"| [{t['name'][lang]}](#{t['id']}) | {data['voices'][t['voice']][lang]} | {rel(t)} "
                    f"| {data['seo'][t['seo']][lang]} | {data['geo'][t['geo']][lang]} |")
    out["matrix"] = "\n".join(rows)

    for voice in data["voices"]:
        parts = []
        for t in (x for x in data["types"] if x["voice"] == voice):
            refs = ", ".join(f"[{r}]({src[r]['url']})" for r in t["refs"])
            parts += [f'<a id="{t["id"]}"></a>', "", f"#### {t['name'][lang]}", "",
                      f"- **{HEAD['what'][lang]}:** {t['what'][lang]}",
                      f"- **{HEAD['rule'][lang]}:** {t['rule'][lang]}",
                      f"- **`rel`:** {rel(t)}.",
                      f"- **SEO:** {data['seo'][t['seo']][lang]}. **GEO:** {data['geo'][t['geo']][lang]}.",
                      f"- **{HEAD['refs'][lang]}:** {refs}.", ""]
        out[f"voice-{voice}"] = "\n".join(parts).rstrip()

    rows = [HEAD["evidence"][lang], "|---|---|---|"]
    for e in data["evidence"]:
        s = src[e["ref"]]
        rows.append(f"| [{s['publisher']}, {s['date'][:4]}]({s['url']}) | {e['finding'][lang]} | {e['limit'][lang]} |")
    out["evidence"] = "\n".join(rows)

    rows = [HEAD["sources"][lang], "|---|---|---|---|"]
    for s in data["sources"]:
        rows.append(f"| {s['id']} | [{s['title']}]({s['url']}) | {s['publisher']} | {s['date']} |")
    out["sources"] = "\n".join(rows)
    return out


def render(text: str, parts: dict[str, str], path: Path) -> str:
    for name, body in parts.items():
        pattern = re.compile(rf"(<!-- BEGIN:{re.escape(name)} -->\n).*?(<!-- END:{re.escape(name)} -->)", re.S)
        if not pattern.search(text):
            fail(f"{path.name}: markers for {name} not found")
        text = pattern.sub(lambda m: m.group(1) + body + "\n" + m.group(2), text)
    return text


def main() -> None:
    check = "--check" in sys.argv
    data = load()
    outputs = {CSV_FILE: build_csv(data)}
    for lang, path in READMES.items():
        outputs[path] = render(path.read_text(encoding="utf-8"), blocks(data, lang), path)
    stale = []
    for path, content in outputs.items():
        current = path.read_text(encoding="utf-8") if path.exists() else ""
        if current != content:
            stale.append(path.name)
            if not check:
                path.write_text(content, encoding="utf-8", newline="\n")
    if check and stale:
        fail("out of date, run python scripts/build.py: " + ", ".join(stale))
    print(f"ok: {len(data['types'])} types, {len(data['evidence'])} studies, {len(data['sources'])} sources"
          + ("" if check else f", updated: {', '.join(stale) or 'nothing'}"))


if __name__ == "__main__":
    main()
