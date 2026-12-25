"""Create a private, offline style picker with embedded renders and a copyable prompt."""
import argparse
from base64 import b64encode
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def image(name):
    path = (ROOT / "references" / name).resolve()
    if path.parent != (ROOT / "references").resolve():
        raise ValueError(name)
    mime = {".jpg":"jpeg", ".png":"png", ".webp":"webp"}[path.suffix]
    return f"data:image/{mime};base64," + b64encode(path.read_bytes()).decode("ascii")


def build():
    data = json.loads((ROOT / "assets/transparent/catalog.json").read_text(encoding="utf-8"))
    for look in data["looks"].values():
        look["image"] = image(look["image"])
    data["sample"] = image("intact.webp")
    data["hybrid"] = image("hybrid.jpg")
    template = (ROOT / "assets/selector.html").read_text(encoding="utf-8")
    return template.replace("__CATALOG__", json.dumps(data, ensure_ascii=False).replace("<",r"\u003c"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("out", type=Path, help="New .html file outside the skill")
    dest = parser.parse_args().out.expanduser().resolve()
    if dest.suffix.lower() != ".html" or dest.exists() or ROOT in dest.parents:
        parser.error("Choose a new .html path outside the installed skill directory.")
    doc = build()
    dest.parent.mkdir(parents=True, exist_ok=True)
    with dest.open("x",encoding="utf-8") as f:
        f.write(doc)
    print(dest)
