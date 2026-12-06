"""Apply audited sourcing-only changes to KiCad symbol libraries."""

import argparse
import json
import os
from pathlib import Path
import re
import tempfile


TOKEN = re.compile(r'"(?:\\.|[^"\\])*"|[()]|[^\s()"]+')
EDITABLE_FIELDS = {
    "Manufacturer", "Manufacturer PN", "Datasheet", "Price", "Description",
    "Wattage", "Tolerance", "Parametric Eq 1 PN", "Parametric Eq 2 PN",
    "Parametric Eq 1 Specs", "Parametric Eq 2 Specs", "Sourcing Status",
}


def decode(token):
    return json.loads(token.group())


def locate_properties(text, names):
    depth = 0
    active_symbol = None
    properties = {}
    tokens = iter(TOKEN.finditer(text))
    for token in tokens:
        if token.group() == "(":
            depth += 1
            if depth not in (2, 3):
                continue
            head = next(tokens, None)
            if head is None or head.group() in {"(", ")"}:
                raise ValueError("Malformed KiCad list")
            if depth == 2 and head.group() == "symbol":
                name = decode(next(tokens))
                if name in names:
                    if name in properties:
                        raise ValueError(f"Duplicate top-level symbol {name}")
                    active_symbol = name
                    properties[name] = {}
            elif depth == 3 and active_symbol and head.group() == "property":
                key = decode(next(tokens))
                value = next(tokens)
                if key in properties[active_symbol]:
                    raise ValueError(f"Duplicate field {key!r} in {active_symbol}")
                properties[active_symbol][key] = value
        elif token.group() == ")":
            if depth == 2:
                active_symbol = None
            depth -= 1
    if depth != 0:
        raise ValueError("Unbalanced KiCad library")
    return properties


def prepare(root, plan):
    root = root.resolve()
    groups = {}
    for edit in plan:
        relative = Path(edit["file"])
        path = (root / relative).resolve()
        if (
            relative.is_absolute() or not path.is_relative_to(root)
            or path.suffix != ".kicad_sym"
            or path.relative_to(root).parts[0] not in {"RES_SYMBOL", "CAP_SYMBOL"}
        ):
            raise ValueError(f"Not a source library path: {relative}")
        by_symbol = groups.setdefault(path, {})
        name = edit["symbol"]
        if name in by_symbol:
            raise ValueError(f"Duplicate plan entry for {path.name}:{name}")
        changes = edit["fields"]
        if not changes or changes.keys() - EDITABLE_FIELDS:
            raise ValueError(f"Invalid sourcing fields for {name}")
        if any(not isinstance(value, str) for value in changes.values()):
            raise ValueError(f"Fields must be strings for {name}")
        if "Manufacturer PN" in changes and changes["Manufacturer PN"] != edit["old_pn"]:
            if not changes["Manufacturer PN"] or not changes.get("Manufacturer") or not changes.get("Datasheet"):
                raise ValueError(f"Replacement for {name} requires PN, manufacturer and datasheet")
            if "Price" not in changes:
                raise ValueError(f"Replacement for {name} must refresh or clear Price")
        by_symbol[name] = edit

    results = {}
    for path, edits in groups.items():
        original = path.read_bytes()
        text = original.decode("utf-8")
        props = locate_properties(text, edits.keys())
        spans = []
        for name, edit in edits.items():
            fields = props.get(name, {})
            current = fields.get("Manufacturer PN")
            if current is None or decode(current) != edit["old_pn"]:
                raise ValueError(f"Expected old PN does not match {path.name}:{name}")
            for key, new in edit["fields"].items():
                if key not in fields:
                    raise ValueError(f"Missing field {key!r} in {path.name}:{name}")
                old = fields[key]
                if decode(old) != new:
                    spans.append((old.start(), old.end(), json.dumps(new, ensure_ascii=False)))
        for start, end, replacement in sorted(spans, reverse=True):
            text = text[:start] + replacement + text[end:]
        if spans:
            results[path] = (original, text.encode("utf-8"))
    return results


def apply(results):
    staged = {}
    try:
        for path, (_, updated) in results.items():
            with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as temporary:
                staged[path] = Path(temporary.name)
                temporary.write(updated)
        for path, (original, _) in results.items():
            if path.read_bytes() != original:
                raise ValueError(f"Library changed during preflight: {path}")
        for path, temporary in staged.items():
            os.replace(temporary, path)
    finally:
        for temporary in staged.values():
            temporary.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="project containing RES_SYMBOL and CAP_SYMBOL")
    parser.add_argument("plan", type=Path, help="JSON array of per-symbol changes")
    parser.add_argument("--apply", action="store_true", help="write the preflighted changes")
    args = parser.parse_args()
    plan = json.loads(args.plan.read_text(encoding="utf-8-sig"))
    if not isinstance(plan, list):
        parser.error("plan must be a JSON array")
    results = prepare(args.root.resolve(), plan)
    if args.apply:
        apply(results)
    print(f"{'Updated' if args.apply else 'Validated'} {len(results)} changed libraries from {len(plan)} entries.")


if __name__ == "__main__":
    main()
