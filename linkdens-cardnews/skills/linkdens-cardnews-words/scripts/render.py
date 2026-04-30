#!/usr/bin/env python3
"""Render an HTML file to a 1080x1080 PNG via Playwright.

Usage:
    render.py --html <path> --out <path> [--wait-ms 500] [--scale 1]

The HTML must produce a 1080x1080 layout (the body should be sized to that).
The script clips exactly the 1080x1080 viewport.

Path placeholder handling:
    HTML may contain `{{PLUGIN_ROOT}}` tokens (e.g. in <img src="...">).
    Before rendering we substitute that token with this plugin's absolute root
    path (computed dynamically from this script's location), so the same skill
    works regardless of how the plugin is installed (user scope, marketplace
    cache, symlink, etc.) and regardless of the user's home directory.
"""
import argparse
import sys
from pathlib import Path

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    print(
        "playwright is required. Install: pip3 install playwright && playwright install chromium",
        file=sys.stderr,
    )
    sys.exit(2)


# scripts/ → linkdens-cardnews-words/ → skills/ → <plugin root>
PLUGIN_ROOT = str(Path(__file__).resolve().parents[3])


def render(html_path: str, out_path: str, wait_ms: int = 500, scale: int = 1) -> None:
    out = Path(out_path).expanduser()
    out.parent.mkdir(parents=True, exist_ok=True)

    src = Path(html_path).expanduser().resolve()
    if not src.exists():
        print(f"HTML not found: {src}", file=sys.stderr)
        sys.exit(1)

    # Substitute {{PLUGIN_ROOT}} placeholder, write the resolved HTML to a
    # sibling .rendered.html, and load that. We keep the resolved file next
    # to the source so relative URLs (if any) still resolve identically.
    raw = src.read_text(encoding="utf-8")
    resolved_html = raw.replace("{{PLUGIN_ROOT}}", PLUGIN_ROOT)
    tmp = src.with_suffix(src.suffix + ".rendered.html")
    tmp.write_text(resolved_html, encoding="utf-8")

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            context = browser.new_context(
                viewport={"width": 1080, "height": 1080},
                device_scale_factor=scale,
            )
            page = context.new_page()
            page.goto(tmp.as_uri())
            page.wait_for_load_state("networkidle")
            # Extra settle time for web fonts (Pretendard / Inter via CDN)
            page.wait_for_timeout(wait_ms)
            page.screenshot(
                path=str(out),
                clip={"x": 0, "y": 0, "width": 1080, "height": 1080},
                omit_background=False,
            )
            browser.close()
    finally:
        # Clean up the temp resolved file regardless of success/failure
        tmp.unlink(missing_ok=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--html", required=True, help="Path to HTML file")
    ap.add_argument("--out", required=True, help="Output PNG path")
    ap.add_argument(
        "--wait-ms",
        type=int,
        default=500,
        help="Extra wait after networkidle (ms) for fonts",
    )
    ap.add_argument(
        "--scale",
        type=int,
        default=1,
        choices=[1, 2],
        help="device_scale_factor: 1 → 1080x1080 PNG, 2 → 2160x2160",
    )
    args = ap.parse_args()
    render(args.html, args.out, args.wait_ms, args.scale)
    print(args.out)


if __name__ == "__main__":
    main()
