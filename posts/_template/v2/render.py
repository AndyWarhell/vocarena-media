import pathlib
import sys
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).parent
slugs = sys.argv[1:]

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
    for slug in slugs:
        pg.goto((ROOT / f"slides-{slug}.html").as_uri())
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(400)
        out = ROOT / "out" / slug
        out.mkdir(parents=True, exist_ok=True)
        for f in out.glob("*.jpg"):
            f.unlink()
        for k, el in enumerate(pg.query_selector_all("section.slide"), 1):
            el.screenshot(path=str(out / f"{k:02d}.jpg"), type="jpeg", quality=92)
        print(slug, k)
    b.close()
