"""Generate the Effect Index and Requirement Index pages from mined db_spec data.

Usage:
    python3 scripts/generate_effect_index.py [path/to/db_spec]

Defaults to ../db_spec (relative to the Quartz repo root). Writes:
    content/Database/Effect Index.md
    content/Database/Requirement Index.md
Re-run after a game patch once db_spec has been re-mined.
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SPEC = Path(sys.argv[1]) if len(sys.argv) > 1 else REPO.parent / "db_spec"
OUT = REPO / "content" / "Database"
MAX_VALUES = 6
MAX_COLLECTIONS = 8


def cell(text):
    """Make text safe for a markdown table cell."""
    if text is None:
        return ""
    return str(text).replace("|", "\\|").replace("\n", " ").strip()


def code(text):
    return f"`{cell(text)}`" if text not in (None, "") else ""


def fmt_values(value):
    if value in (None, ""):
        return ""
    vals = value if isinstance(value, list) else [value]
    shown = ", ".join(code(v) for v in vals[:MAX_VALUES])
    if len(vals) > MAX_VALUES:
        shown += f" … (+{len(vals) - MAX_VALUES} more)"
    return shown


def fmt_required(req):
    if req in (None, ""):
        return ""
    return "Yes" if str(req) in ("1", "True", "true") else "No"


def notes(info):
    parts = []
    if info.get("Description"):
        parts.append(cell(info["Description"]))
    if info.get("DatabaseKind"):
        parts.append(f"Kind: {code(info['DatabaseKind'])}")
    lo, hi = info.get("MinValue"), info.get("MaxValue")
    if lo not in (None, "") or hi not in (None, ""):
        parts.append(f"Range: {cell(lo) or '…'} to {cell(hi) or '…'}")
    scaling = info.get("Type,Extra,SecondExtra") or []
    if scaling and scaling[0]:
        extra = ", ".join(cell(x) for x in scaling[1:] if x)
        parts.append(f"Seen scaled with {code(scaling[0])}" + (f" ({extra})" if extra else ""))
    if info.get("MinedExclusions"):
        parts.append("Never used together with " + ", ".join(code(x) for x in info["MinedExclusions"]))
    return "<br>".join(parts)


def entry(name, data, collections=None):
    lines = [f"### {name}"]
    meta = []
    if data.get("Object"):
        meta.append("**Works on:** " + ", ".join(data["Object"]))
    if collections:
        shown = ", ".join(code(c) for c in collections[:MAX_COLLECTIONS])
        if len(collections) > MAX_COLLECTIONS:
            shown += f" … (+{len(collections) - MAX_COLLECTIONS} more)"
        meta.append("**Seen with collections:** " + shown)
    for group in data.get("Exclusionary_Arguments") or []:
        meta.append("**Use only one of:** " + " / ".join(code(x) for x in group))
    if meta:
        lines.append("<br>".join(meta))
        lines.append("")
    args = data.get("Arguments") or {}
    if not args:
        lines.append("*No arguments.*")
        return "\n".join(lines)
    lines.append("| Argument | Type | Required | Default | In every use | Example values | Notes |")
    lines.append("|---|---|---|---|---|---|---|")
    for arg in sorted(args):
        info = args[arg]
        lines.append("| " + " | ".join([
            code(arg),
            cell(info.get("ArgumentType")),
            fmt_required(info.get("Required")),
            code(info.get("DefaultValue")),
            "✓" if info.get("MinedNeeded") else "",
            fmt_values(info.get("Value")),
            notes(info),
        ]) + " |")
    return "\n".join(lines)


def page(title, description, intro, entries):
    head = f"---\ntitle: {title}\ndescription: {description}\nenableToc: false\n---\n"
    return head + intro.strip() + "\n\n" + "\n\n".join(entries) + "\n"


COLUMNS = """
How to read each table:
- **Works on**: the kinds of object this has been seen working on, e.g. City, Player, Unit, Plot.
- **Type**, **Required**, **Default** and the description in **Notes** come from Firaxis' own *GameEffectArguments* table. Blank means Firaxis didn't fill it in.
- **In every use**: every base game use sets this argument, so you probably need it too.
- **Example values**: values Firaxis uses, so you can see the expected format.
- **Never used together with**: Firaxis never sets these arguments on the same modifier, usually because they are alternatives (like a flat `Amount` vs a `Percent`).

The data is mined from the base game database and its uses, not from documentation, so treat it as a strong hint rather than a guarantee. Use your browser's Ctrl-F, or the site search, to find an entry.
"""


def main():
    effects = json.loads((SPEC / "ModArgInfo.json").read_text())
    reqs = json.loads((SPEC / "RequirementInfo.json").read_text())
    coll_map = json.loads((SPEC / "CollectionEffectMap.json").read_text())

    effect_collections = defaultdict(list)
    for coll, effs in coll_map.items():
        for eff in effs:
            effect_collections[eff].append(coll)

    OUT.mkdir(parents=True, exist_ok=True)

    effect_intro = f"""
Every Effect used in the base game ({len(effects)} of them) and the arguments it takes. This is what goes in *ModifierArguments*, or as `<Argument>` tags in GameEffects XML. See [[Modifiers]] for how they fit together, and the [[Requirement Index]] for requirements.

**Seen with collections** lists the collections Firaxis pairs each effect with in *DynamicModifiers*.
{COLUMNS}"""
    (OUT / "Effect Index.md").write_text(page(
        "Effect Index",
        "Every Civ VII modifier Effect and the arguments it takes.",
        effect_intro,
        [entry(k, effects[k], sorted(effect_collections.get(k, []))) for k in sorted(effects)],
    ))

    req_intro = f"""
Every Requirement type used in the base game ({len(reqs)} of them) and the arguments it takes. This is what goes in *RequirementArguments*, or as `<Argument>` tags inside a `<Requirement>` in GameEffects XML. See [[Modifiers]] for how they fit together, and the [[Effect Index]] for effects.

**Works on** matters most here: a requirement that works on a Unit will never be satisfied when the subject is a City.
{COLUMNS}"""
    (OUT / "Requirement Index.md").write_text(page(
        "Requirement Index",
        "Every Civ VII Requirement type and the arguments it takes.",
        req_intro,
        [entry(k, reqs[k]) for k in sorted(reqs)],
    ))
    print(f"Wrote {len(effects)} effects and {len(reqs)} requirements to {OUT}")


if __name__ == "__main__":
    main()
