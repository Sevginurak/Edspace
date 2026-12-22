#!/usr/bin/env python3
"""Bundle src/index.html + assets/ into one self-contained HTML file.

Usage: python3 walkthrough/build.py
Output: walkthrough/walkthrough-animations.html
"""
import base64
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
MIME = {".webp": "image/webp", ".png": "image/png", ".svg": "image/svg+xml"}


def b64(data: bytes) -> str:
    return base64.b64encode(data).decode()


def main() -> None:
    uris, svgs = {}, {}
    for path in sorted(ASSETS.rglob("*")):
        if path.suffix not in MIME:
            continue
        key = path.relative_to(ASSETS).with_suffix("").as_posix()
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
    out = ROOT / "walkthrough-animations.html"
    out.write_text(html)
    print(f"wrote {out.relative_to(ROOT.parent)} ({out.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
