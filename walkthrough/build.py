#!/usr/bin/env python3
"""Bundle src/index.html + assets/ into one self-contained HTML file.

Usage: python3 walkthrough/build.py
Output: walkthrough/walkthrough-animations.html (side by side, autoplay)
        walkthrough/walkthrough-prototype.html (one phone at a time, interactive)
        walkthrough/prototype-<alternative>.html (one alternative, full screen, for phones)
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
    outs = [("walkthrough-animations.html", html), ("walkthrough-prototype.html", proto)]
    # one full-screen file per alternative, for opening on a phone: no frame, status bar or home indicator
    for key, slug, title in (("b", "route-ring", "Route ring"), ("c", "location-pin", "Location pin"), ("d", "on-the-map", "On the map")):
        full = (
            proto.replace("/*@FULL@*/''", f"'{key}'")
            .replace("<title>Riders Club — Walkthrough prototypes</title>", f"<title>Riders Club — {title}</title>")
            .replace('<meta name="viewport" content="width=device-width, initial-scale=1">',
                     '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover, user-scalable=no">'
                     '<meta name="apple-mobile-web-app-capable" content="yes">')
        )
        outs.append((f"prototype-{slug}.html", full))
    for name, text in outs:
        out = ROOT / name
        out.write_text(text)
        print(f"wrote {out.relative_to(ROOT.parent)} ({out.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
