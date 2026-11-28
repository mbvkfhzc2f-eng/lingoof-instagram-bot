#!/usr/bin/env python3
"""Instagram token'ını GH_PAT gerekmeden canlı tutar; Facebook token'ının süresini izler.

Meta her yenilemede yeni bir uzun ömürlü Instagram token'ı (60 gün) verir. GitHub secret'ı iş akışının içinden
güncellemek GH_PAT ister. GH_PAT yoksa yeni token, IG_TOKEN secret'ından türetilen anahtarla AES-256 ile şifrelenir ve
GitHub Actions önbelleğine (.igtok/tok.enc) yazılır. Önbellek depoda görünmez, yalnızca bu deponun iş akışları erişir;
anahtar olmadan şifresi çözülemez. Token'lar hiçbir zaman günlüğe yazılmaz (::add-mask::).

  python3 token_store.py load      önbellekte geçerli bir token varsa sonraki adımlara IG_TOKEN_LIVE olarak verir
  python3 token_store.py refresh   güncel token'ı yeniler; yenisi önbelleğe (GH_PAT varsa secret'a da) yazılır
  python3 token_store.py fbcheck   FB_TOKEN geçerli mi, süresi ne zaman doluyor
"""
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

STORE = Path('.igtok/tok.enc')
IG_API = 'https://graph.instagram.com'
FB_API = 'https://graph.facebook.com/v24.0'


def secret():
    k = os.environ.get('IG_TOKEN', '').strip()
    if not k:
        sys.exit('IG_TOKEN secret tanımlı değil.')
    return k


def mask(value):
    print(f'::add-mask::{value}', flush=True)


def openssl(args, data, key):
    env = dict(os.environ, IGK=key)
    r = subprocess.run(['openssl', 'enc', '-aes-256-cbc', '-pbkdf2', '-iter', '200000', '-md', 'sha256'] + args + ['-pass', 'env:IGK'],
                       input=data, capture_output=True, env=env)
    return r.returncode == 0, r.stdout


def get(base, path, params):
    url = f'{base}/{path}?{urllib.parse.urlencode(params)}'
    try:
        with urllib.request.urlopen(url, timeout=30) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        try:
            msg = json.loads(e.read()).get('error', {}).get('message', '')
        except Exception:
            msg = ''
        return {'_error': f'HTTP {e.code} {msg}'[:200]}
    except Exception as e:
        return {'_error': type(e).__name__}


def ig_valid(tok):
    d = get(IG_API, 'me', {'fields': 'user_id,username', 'access_token': tok})
    return '_error' not in d and bool(d.get('user_id') or d.get('id'))


def stored():
    """Önbellekteki token (çözülebilir ve biçimi doğruysa)."""
    if not STORE.exists():
        return None
    ok, raw = openssl(['-d', '-in', str(STORE)], None, secret())
    if not ok:
        return None
    tok = raw.decode('utf-8', 'ignore').strip()
    if len(tok) < 50 or not tok.isalnum():
        return None
    return tok


def load():
    tok = stored()
    if not tok:
        print('Önbellekte token yok; IG_TOKEN secret kullanılacak.')
        return 0
    mask(tok)
    if not ig_valid(tok):
        print('Önbellekteki token geçersiz; IG_TOKEN secret kullanılacak.')
        return 0
    with open(os.environ['GITHUB_ENV'], 'a') as f:
        f.write(f'IG_TOKEN_LIVE={tok}\n')
    print('Güncel Instagram token önbellekten alındı.')
    return 0


def output(key, value):
    if os.environ.get('GITHUB_OUTPUT'):
        with open(os.environ['GITHUB_OUTPUT'], 'a') as f:
            f.write(f'{key}={value}\n')


def refresh():
    base = secret()
    cur = stored() or base
    src = 'önbellek' if cur != base else 'secret'
    mask(cur)
    d = get(IG_API, 'refresh_access_token', {'grant_type': 'ig_refresh_token', 'access_token': cur})
    new = (d.get('access_token') or '').strip()
    if not new:
        if ig_valid(cur):
            print(f'Token şimdilik yenilenmedi ama geçerli ({src}); bir sonraki çalışmada tekrar denenecek. {d.get("_error", "")}')
            return 0
        print(f"::error::Instagram token'ı geçersiz ya da süresi dolmuş ({src}). README'deki adımla yeni token üretip IG_TOKEN secret'ını güncelle.")
        return 1
    mask(new)
    days = int(d.get('expires_in', 0)) // 86400
    if new == cur:
        print(f'Token uzatıldı: {days} gün geçerli ({src}).')
        return 0
    if not ig_valid(new):
        print('::error::Meta yeni bir token verdi ama doğrulanamadı; mevcut token kullanılmaya devam ediyor.')
        return 1
    STORE.parent.mkdir(exist_ok=True)
    ok, _ = openssl(['-salt', '-out', str(STORE)], new.encode(), base)
    if not ok:
        print('::error::Yeni token şifrelenemedi.')
        return 1
    output('saved', 'true')
    print(f'Yeni token şifrelenip önbelleğe yazıldı: {days} gün geçerli, her yenilemede tekrar uzar.')
    pat = os.environ.get('GH_PAT', '').strip()
    if pat:
        r = subprocess.run(['gh', 'secret', 'set', 'IG_TOKEN', '--repo', os.environ['REPO']], input=new.encode(),
                           capture_output=True, env=dict(os.environ, GH_TOKEN=pat))
        print('IG_TOKEN secret da güncellendi.' if r.returncode == 0 else '(Not) GH_PAT ile secret güncellenemedi; önbellek yeterli.')
    return 0


def fbcheck():
    tok = os.environ.get('FB_TOKEN', '').strip()
    if not tok:
        print('FB_TOKEN tanımlı değil; bot Instagram token\'ıyla çalışır (lisanslı müzik eklenemez).')
        return 0
    mask(tok)
    d = get(FB_API, 'debug_token', {'input_token': tok, 'access_token': tok}).get('data')
    if not d:
        me = get(FB_API, 'me', {'fields': 'id', 'access_token': tok})
        if '_error' in me:
            print(f"::error::FB_TOKEN geçersiz ({me['_error']}). Paylaşım Instagram token'ına düşer; lisanslı müzik için yeni Facebook token'ı gerekir.")
            return 1
        print('Facebook token geçerli (süre bilgisi okunamadı).')
        return 0
    now = time.time()

    def left(ts):
        return 'süresiz' if not ts else f'{max(0, (ts - now)) / 86400:.0f} gün'
    exp, data_exp = d.get('expires_at', 0), d.get('data_access_expires_at', 0)
    print(f"Facebook token: {d.get('type', '?')}, {'geçerli' if d.get('is_valid') else 'GEÇERSİZ'}, "
          f"süresi: {left(exp)}, veri erişimi: {left(data_exp)}, izinler: {', '.join(d.get('scopes', []))}")
    if not d.get('is_valid'):
        print("::error::FB_TOKEN geçersiz. Paylaşım Instagram token'ına düşer; lisanslı müzik için yeni Facebook token'ı gerekir.")
        return 1
    soon = [ts for ts in (exp, data_exp) if ts]
    if soon and min(soon) - now < 14 * 86400:
        print(f"::warning title=Facebook token'ı bitiyor::FB_TOKEN {left(min(soon))} içinde geçersiz olacak. "
              "Bitince paylaşım Instagram token'ıyla sürer, lisanslı müzik eklenmez.")
    return 0


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    fn = {'load': load, 'refresh': refresh, 'fbcheck': fbcheck}.get(cmd)
    if not fn:
        sys.exit(__doc__)
    sys.exit(fn())
