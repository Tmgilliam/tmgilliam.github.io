"""Run with Python 3 and Playwright Chromium from the repository root."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH") or None)
    for width in (390, 1280):
        page = browser.new_page(viewport={"width": width, "height": 850})
        errors = []
        page.on("pageerror", lambda exc: errors.append(str(exc)))
        page.goto((Path(__file__).resolve().parents[1] / "static/shipments.html").as_uri())
        def check(expected):
            actual = [int(page.inner_text("#" + key)) for key in ("matched","review","gap","count")]
            assert actual == expected, actual
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        def process():
            page.click("button[type=submit]")
        check([1,1,2,0])
        process()
        check([1,1,2,1])
        process()
        assert "Duplicate" in page.inner_text("#state")
        check([1,1,2,1])
        page.fill("#qty","10")
        process()
        assert "Conflict" in page.inner_text("#state")
        check([1,1,2,1])
        page.click("button[type=reset]")
        for invalid in ("-1","0.5","1000",""):
            page.fill("#qty",invalid)
            process()
            check([1,1,2,0])
        for qty in (0,10,12):
            page.fill("#qty",str(qty))
            process()
            check([2,0,0,1] if qty==10 else [1,1,abs(qty-10),1])
            page.click("button[type=reset]")
        assert not errors, errors
        page.close()
        print("PASS",width)
    browser.close()
