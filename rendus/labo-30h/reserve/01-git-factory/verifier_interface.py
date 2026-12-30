"""Contrôle facultatif par navigateur local headless + Playwright, hors ligne."""
import argparse
from pathlib import Path
from playwright.sync_api import sync_playwright
p=argparse.ArgumentParser();p.add_argument('chromium',type=Path);p.add_argument('--captures',type=Path);a=p.parse_args()
url=Path(__file__).with_name('GIT-FACTORY.html').resolve().as_uri()
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=str(a.chromium.resolve()))
    for w,h in ((1280,800),(390,844)):
        page=browser.new_page(viewport={'width':w,'height':h})
        errs=[];external=[]
        page.on('pageerror',lambda e:errs.append(str(e)))
        page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http://','https://')) else None)
        page.goto(url)
        assert page.locator('#steps button').count()==8
        for n in range(8):
            page.locator('#steps button').nth(n).click()
            assert 'masquée' in page.locator('#label').inner_text().casefold()
            page.locator('#reveal').click()
            assert 'rc=0' in page.locator('#label').inner_text().casefold()
            assert page.locator('.card.focus').count()>=1
            assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth')
        assert not external and not errs,(external,errs)
        if a.captures:
            a.captures.mkdir(exist_ok=True,parents=True)
            page.screenshot(path=str(a.captures/f'factory-{w}.png'),full_page=True)
        page.close()
        print(f'{w}px : 8 boutons et révélations, pas de requête externe/erreur JS/débordement')
    browser.close()
