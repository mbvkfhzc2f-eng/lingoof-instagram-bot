#!/usr/bin/env python3
"""Threads için tek görsellik V3 özet kartları (1080×1350, Goof 2.0).

Instagram carousel'larıyla aynı tasarım dili: krem zemin, mor vurgu, Bricolage başlık, DM Sans metin, build 140 Goof pozları.
Kullanım: python3 threads_cards.py plans/threads_kartlar.json [id ...]  → out/threads/<id>.jpg
"""
import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

from render import CH, CW, OUT, doc, esc, open_page, save_jpeg, serve


def card_html(s):
    rows = s['rows']
    n = len(rows)
    bullet = (f'flex:none;width:52px;height:52px;border-radius:50%;background:var(--purple);color:#fff;display:grid;place-items:center;'
              f"font:800 28px/1 'DM Sans'")
    if n >= 8:          # çok satır: İngilizce ve Türkçe aynı satırda
        items = ''.join(
            f'<div style="display:flex;gap:22px;align-items:center;padding:13px 0;{"border-top:3px solid var(--track);" if i else ""}">'
            f'<div style="{bullet}">{i + 1}</div><div style="font:700 40px/1.2 \'DM Sans\';letter-spacing:-0.4px;color:var(--text)">'
            f'{esc(r["en"])} <span style="font-weight:500;font-size:32px;color:var(--text-2)">&nbsp;{esc(r["tr"])}</span></div></div>'
            for i, r in enumerate(rows))
    else:
        en_px, tr_px, pad = (46, 31, 15) if n <= 6 else (42, 29, 11)
        items = ''.join(
            f'<div style="display:flex;gap:24px;align-items:flex-start;padding:{pad}px 0;{"border-top:3px solid var(--track);" if i else ""}">'
            f'<div style="{bullet};margin-top:2px">{i + 1}</div>'
            f'<div style="display:flex;flex-direction:column;gap:4px">'
            f'<div style="font:700 {en_px}px/1.15 \'DM Sans\';letter-spacing:-0.5px;color:var(--text)">{esc(r["en"])}</div>'
            f'<div style="font:500 {tr_px}px/1.25 \'DM Sans\';color:var(--text-2)">{esc(r["tr"])}</div></div></div>'
            for i, r in enumerate(rows))
    return f'''<div class="bg"></div>
<div class="badge" style="position:absolute;left:72px;top:84px">{esc(s.get('badge', 'HAFTANIN ÖZETİ'))}</div>
<div class="hook" style="position:absolute;left:72px;top:176px;width:700px;--hs:{s.get('title_size', 84)}px">{s['title']}</div>
<div class="goofbox" style="position:absolute;width:{s.get('goof_size', 300)}px;height:{s.get('goof_size', 300)}px;right:24px;top:40px">
 <div class="shadow"></div><img src="/goof/{s.get('goof', 'goof_wink')}.png"></div>
<div style="position:absolute;left:72px;right:72px;top:{s.get('list_y', 360)}px;background:#fff;border-radius:44px;padding:16px 44px;
 box-shadow:var(--shadow-card)">{items}</div>
<div class="brand" style="position:absolute;left:72px;bottom:64px"><img src="/goof/goof_avatar.png">LINGOOF</div>
<div style="position:absolute;right:72px;bottom:74px;font:700 34px/1 'DM Sans';color:var(--purple)">{esc(s.get('footer', "Kaydet · Goof'la sesli prova"))}</div>'''


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    specs = json.loads(Path(args[0]).read_text(encoding='utf-8'))
    only = set(args[1:])
    out = OUT / 'threads'
    out.mkdir(parents=True, exist_ok=True)
    serve()
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path='/usr/bin/google-chrome',
                                    args=['--force-color-profile=srgb', '--disable-lcd-text', '--hide-scrollbars'])
        for s in specs:
            if only and s['id'] not in only:
                continue
            pg = open_page(browser, s['id'], doc(card_html(s), '', CW, CH, 'day'), CW, CH)
            # taşma denetimi: liste kartı altbilgiye ve kenarlara değmesin
            box = pg.evaluate('''() => { const l = document.querySelector('.bg ~ div[style*="border-radius:44px"]').getBoundingClientRect();
                const h = document.querySelector('.hook').getBoundingClientRect();
                return {list_bottom: l.bottom, hook_bottom: h.bottom, list_top: l.top}; }''')
            ok = box['list_bottom'] <= 1200 and box['hook_bottom'] <= box['list_top'] - 16
            save_jpeg(pg.screenshot(type='png'), out / f'{s["id"]}.jpg', 93)
            pg.close()
            print(('tamam' if ok else 'TAŞMA'), s['id'], box, flush=True)
        browser.close()


if __name__ == '__main__':
    main()
