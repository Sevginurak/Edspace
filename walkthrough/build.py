#!/usr/bin/env python3
"""Bundle src/index.html + assets/ into one self-contained HTML file.

Usage: python3 walkthrough/build.py
Output: walkthrough/walkthrough-animations.html (side by side, autoplay)
        walkthrough/walkthrough-prototype.html (one phone at a time, interactive)
"""
import base64
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
MIME = {".webp": "image/webp", ".png": "image/png", ".svg": "image/svg+xml"}


META_PROTO = (
    'content="Clickable phone prototypes of three alternative onboarding walkthroughs for a motorcycle '
    'app, shown one at a time. Choose an alternative, then tap Continue, Skip and back, swipe between '
    'the steps (record, plan, ride together, log in) or jump to a step, and watch each transition play."'
)


def b64(data: bytes) -> str:
    return base64.b64encode(data).decode()


def main() -> None:
    src = (ROOT / "src" / "index.html").read_text()
    uris, svgs = {}, {}
    for path in sorted(ASSETS.rglob("*")):
        if path.suffix not in MIME:
            continue
        key = path.relative_to(ASSETS).with_suffix("").as_posix()
        if key.startswith("j/") and f"'{key}'" not in src:
            continue  # journey assets are bundled only once a screen uses them
        data = path.read_bytes()
        uris[key] = f"data:{MIME[path.suffix]};base64,{b64(data)}"
        if path.suffix == ".svg":
            svgs[key] = data.decode()

    font = b64((ASSETS / "font" / "noto-sans-latin.woff2").read_bytes())
    font_css = (
        "@font-face{font-family:'Noto Sans';font-style:normal;font-weight:100 900;"
        f"font-display:block;src:url(data:font/woff2;base64,{font}) format('woff2');}}"
    )
    data_js = "const A=" + json.dumps(uris) + ";\nconst S=" + json.dumps(svgs) + ";"
    data_js = data_js.replace("</", "<\\/")

    html = (ROOT / "src" / "index.html").read_text()
    html = html.replace("/*@FONT@*/", font_css).replace("/*@ASSETS@*/", data_js)
    META_ANIM = html[html.index('content="Three animated'):html.index('">', html.index('content="Three animated')) + 1]
    proto = (
        html.replace("/*@PROTO@*/false", "true")
        .replace("<title>Riders Club — Walkthrough alternatives in motion</title>",
                 "<title>Riders Club — Walkthrough prototypes</title>")
        .replace(META_ANIM, META_PROTO)
    )
    for name, text in (("walkthrough-animations.html", html), ("walkthrough-prototype.html", proto)):
        out = ROOT / name
        out.write_text(text)
        print(f"wrote {out.relative_to(ROOT.parent)} ({out.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
