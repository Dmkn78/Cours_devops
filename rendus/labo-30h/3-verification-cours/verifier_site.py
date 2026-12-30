"""Contrôle du site sur localhost avec Chromium; ne publie rien."""
import argparse, contextlib, functools, http.server, threading
from pathlib import Path
from playwright.sync_api import sync_playwright
p=argparse.ArgumentParser()
p.add_argument('clone',type=Path)
p.add_argument('--chromium',default='/usr/bin/chromium')
a=p.parse_args()
class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
with http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=a.clone/'docs')) as s:
    th=threading.Thread(target=s.serve_forever,daemon=True); th.start()
    try:
        url=f'http://127.0.0.1:{s.server_port}/'
        with sync_playwright() as pw:
            browser=pw.chromium.launch(executable_path=a.chromium,args=['--no-sandbox'])
            for width in (1280,390):
                page=browser.new_page(viewport={'width':width,'height':900})
                errors=[];page.on('pageerror',lambda e: errors.append(str(e)))
                page.goto(url)
                buttons=page.locator('#chapters button')
                buttons.last.wait_for()
                assert buttons.count()==16
                assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), f'débordement à {width}'
                for i in range(16):
                    buttons.nth(i).click()
                    page.wait_for_function('(i) => document.querySelectorAll("#chapters button")[i].getAttribute("aria-current") === "true"',arg=i)
                    page.wait_for_function('document.querySelector("#player").readyState >= 1 || document.querySelector("#player").error !== null')
                    metadata=page.locator('#player').evaluate('(v) => ({duration:v.duration,error:v.error?.code || 0,tracks:v.querySelectorAll("track").length})')
                    assert metadata['error']==0, f'chapitre {i+1}, erreur média {metadata}'
                    assert metadata['duration']>0
                    assert metadata['tracks']==int(i>=13)
                    page.locator('#player').evaluate('(v) => v.pause()')
                assert not errors, errors
                print(f'{width}px : 16 chapitres, métadonnées et pistes contrôlées ; aucun overflow ni erreur JS')
                page.close()
            browser.close()
    finally:
        s.shutdown()
