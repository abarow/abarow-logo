# Copyright 2026 Mehmet ERGULCU and the abarow contributors
# SPDX-License-Identifier: Apache-2.0

# Run by build.py (shares its names): writes logo/index.html, which opens by double-click and loads nothing external.
mono_mark = lambda: f'<svg viewBox="{MARK_VB}" aria-hidden="true">{mark(mono="currentColor")}</svg>'
mono_lock = lambda: f'<svg viewBox="{LOCK_VB}" aria-hidden="true">{mark(mono="currentColor")}{word("currentColor")}</svg>'
sizes = "".join(f'<figure><img src="abarow-isaret.svg" width="{p}" height="{p}" alt=""><figcaption>{p}</figcaption></figure>' for p in (16, 24, 32, 48, 64, 128))
fav = "".join(f'<figure><img src="favicon.svg" width="{p}" height="{p}" alt=""><figcaption>{p}</figcaption></figure>' for p in (16, 24, 32))
zoom = "".join(f'<figure><canvas data-src="{f}" width="16" height="16"></canvas><figcaption>{c}</figcaption></figure>'
               for f, c in (("abarow-isaret.svg", "işaret, 16 px ×8"), ("favicon.svg", "favicon, 16 px ×8")))
page = f'''<!doctype html>
<html lang="tr">
<!--
  Copyright 2026 Mehmet ERGULCU and the abarow contributors
  SPDX-License-Identifier: Apache-2.0

  abarow logosu: dosyalar, açık/koyu zemin, küçük boyutlar, tek renk. kaynak/build.py yazar; elle değiştirmeyin.
  Yazı, Bricolage Grotesque 600'ün çizgiye çevrilmiş hâli.
-->
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>abarow logosu</title>
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="fonts/fonts.css">
<style>
:root {{ --paper:#f5f4ef; --surface:#fff; --ink:#16181d; --muted:#5a606b; --line:#dddbd3; --dark:#0f1113; --dark-ink:#e7e9ec; --dark-line:#2a2e35;
  font: 400 16px/1.55 'IBM Plex Sans', 'Segoe UI', system-ui, sans-serif; color: var(--ink); background: var(--paper); }}
body {{ margin: 0; }}
main {{ max-width: 1080px; margin: 0 auto; padding: 48px 24px 80px; }}
h1, h2 {{ font-family: 'Bricolage Grotesque', 'Segoe UI', system-ui, sans-serif; font-weight: 800; letter-spacing: -0.02em; line-height: 1.1; }}
h1 {{ font-size: 2.4rem; margin: 0 0 8px; }}
h2 {{ font-size: 1.35rem; margin: 56px 0 14px; }}
p.lead {{ color: var(--muted); max-width: 66ch; margin: 0; }}
.grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }}
.panel {{ border: 1px solid var(--line); border-radius: 14px; background: var(--surface); padding: 32px; display: flex; flex-wrap: wrap; gap: 28px; align-items: center; justify-content: center; min-height: 140px; box-sizing: border-box; }}
.panel.dark {{ background: var(--dark); border-color: var(--dark-line); color: var(--dark-ink); }}
.panel.paper {{ background: var(--paper); }}
.panel.tall {{ height: calc(100% - 30px); }}
.panel .lock {{ width: min(100%, 360px); }}
.panel svg {{ display: block; }}
.label {{ font: 500 0.8rem/1.3 'IBM Plex Mono', ui-monospace, monospace; color: var(--muted); margin: 8px 2px 0; }}
figure {{ margin: 0; display: grid; justify-items: center; gap: 6px; }}
figcaption {{ font: 0.75rem 'IBM Plex Mono', ui-monospace, monospace; color: var(--muted); }}
.dark figcaption {{ color: #9ca3ad; }}
canvas {{ width: 128px; height: 128px; image-rendering: pixelated; border: 1px dashed var(--line); }}
.dark canvas {{ border-color: var(--dark-line); }}
.before {{ width: 100%; max-width: 420px; border-radius: 10px; display: block; }}
.swatches {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; }}
.sw {{ border: 1px solid var(--line); border-radius: 12px; overflow: hidden; background: var(--surface); }}
.sw i {{ display: block; height: 64px; }}
.sw div {{ padding: 10px 12px; font-size: 0.9rem; }}
code {{ font: 500 0.85em 'IBM Plex Mono', ui-monospace, monospace; }}
table {{ border-collapse: collapse; width: 100%; font-size: 0.95rem; }}
td {{ border-top: 1px solid var(--line); padding: 8px 10px 8px 0; vertical-align: top; }}
td:first-child {{ font-family: 'IBM Plex Mono', ui-monospace, monospace; font-size: 0.85rem; white-space: nowrap; }}
a {{ color: inherit; }}
@media (max-width: 760px) {{ .grid, .swatches {{ grid-template-columns: 1fr; }} }}
</style>
</head>
<body>
<main>
<h1>abarow logosu</h1>
<p class="lead">İlk tasarımın fikri korundu: A harfi yukarı ok olarak kahve kupasından yükseliyor. Soğuk renk kodu, sıcak renk kahveyi anlatıyor. Binary, süslü parantezler, buhar ve parlama çıkarıldı. Kupanın ağzı A'nın ara çizgisi oldu. A ve kupa aynı ince çizgiyle çizildi: 3 birim (64 birimlik ızgarada). Logo tek renkte de okunuyor; 32 pikselin altında favicon.svg kullanılmalı.</p>

<h2>Önce ve sonra</h2>
<div class="grid">
  <div><div class="panel dark"><img class="before" src="ilk-tasarim.png" alt="İlk tasarım"></div><p class="label">ilk tasarım</p></div>
  <div><div class="panel dark tall"><img class="lock" src="abarow-logo-koyu-zemin.svg" alt="abarow"></div><p class="label">abarow-logo-koyu-zemin.svg</p></div>
</div>

<h2>Açık ve koyu zemin</h2>
<div class="grid">
  <div><div class="panel paper"><img class="lock" src="abarow-logo-acik-zemin.svg" alt="abarow"></div><p class="label">abarow-logo-acik-zemin.svg</p></div>
  <div><div class="panel dark"><img class="lock" src="abarow-logo-koyu-zemin.svg" alt="abarow"></div><p class="label">abarow-logo-koyu-zemin.svg</p></div>
  <div><div class="panel"><img src="abarow-isaret.svg" width="120" height="120" alt="abarow"></div><p class="label">abarow-isaret.svg</p></div>
  <div><div class="panel dark"><img src="abarow-isaret.svg" width="120" height="120" alt="abarow"></div><p class="label">abarow-isaret.svg</p></div>
</div>

<h2>Küçük boyutlar</h2>
<div class="grid">
  <div><div class="panel">{sizes}</div><p class="label">işaret, piksel</p></div>
  <div><div class="panel dark">{sizes}</div><p class="label">işaret, piksel</p></div>
  <div><div class="panel">{fav}{zoom}</div><p class="label">favicon.svg: çizgiler 4,5 birim</p></div>
  <div><div class="panel dark">{fav}{zoom}</div><p class="label">favicon.svg</p></div>
</div>

<h2>Tek renk</h2>
<p class="lead">Fatura, kaşe, fiş yazıcısı, gravür ve tek renk baskı için. Dosyalar <code>currentColor</code> kullanır: sayfaya gömüldüğünde yazının rengini alır, tek başına açılınca siyahtır.</p>
<div class="grid" style="margin-top:16px">
  <div><div class="panel" style="color:#000"><div class="lock">{mono_lock()}</div></div><p class="label">abarow-logo-tek-renk.svg, siyah</p></div>
  <div><div class="panel dark" style="color:#fff"><div class="lock">{mono_lock()}</div></div><p class="label">abarow-logo-tek-renk.svg, beyaz</p></div>
  <div><div class="panel" style="background:{COOL};border-color:{COOL};color:#fff"><div style="width:96px">{mono_mark()}</div><div style="width:96px;color:{INK_LIGHT}">{mono_mark()}</div></div><p class="label">abarow-isaret-tek-renk.svg, renkli zeminde</p></div>
  <div><div class="panel" style="background:{WARM};border-color:{WARM};color:#fff"><div style="width:96px">{mono_mark()}</div><div style="width:96px;color:{INK_LIGHT}">{mono_mark()}</div></div><p class="label">abarow-isaret-tek-renk.svg, renkli zeminde</p></div>
</div>

<h2>Renkler</h2>
<div class="swatches">
  <div class="sw"><i style="background:{COOL}"></i><div><b>Kod</b> · <code>{COOL}</code><br>A ve ok</div></div>
  <div class="sw"><i style="background:{WARM}"></i><div><b>Kahve</b> · <code>{WARM}</code><br>kupa</div></div>
  <div class="sw"><i style="background:{INK_LIGHT}"></i><div><b>Yazı, açık zemin</b> · <code>{INK_LIGHT}</code></div></div>
  <div class="sw"><i style="background:{INK_DARK}"></i><div><b>Yazı, koyu zemin</b> · <code>{INK_DARK}</code></div></div>
</div>
<p class="label">İki renk de sitenin açık (#f5f4ef) ve koyu (#0f1113) zemininde 3:1'in üstünde kontrast verir.</p>

<h2>Dosyalar</h2>
<table>
  <tr><td><a href="abarow-logo-acik-zemin.svg">abarow-logo-acik-zemin.svg</a></td><td>İşaret ve yazı, açık zemin için.</td></tr>
  <tr><td><a href="abarow-logo-koyu-zemin.svg">abarow-logo-koyu-zemin.svg</a></td><td>İşaret ve yazı, koyu zemin için.</td></tr>
  <tr><td><a href="abarow-logo-tek-renk.svg">abarow-logo-tek-renk.svg</a></td><td>Tek renk (<code>currentColor</code>).</td></tr>
  <tr><td><a href="abarow-isaret.svg">abarow-isaret.svg</a></td><td>Yalnız işaret: uygulama ikonu, profil resmi, sosyal medya.</td></tr>
  <tr><td><a href="abarow-isaret-tek-renk.svg">abarow-isaret-tek-renk.svg</a></td><td>Yalnız işaret, tek renk.</td></tr>
  <tr><td><a href="favicon.svg">favicon.svg</a></td><td>Tarayıcı sekmesi ve 32 pikselin altı: çizgiler daha kalın, boşluk daha az.</td></tr>
</table>
<p class="label">Yazı, sitenin başlık yazı tipi Bricolage Grotesque 600 ile yazılıp çizgiye çevrildi. Yazı tipi yüklü olmasa da logo aynı görünür. Küçük harflerin üst hizası kupanın ağzıyla, taban çizgisi kupanın dibiyle aynı hizada.</p>
</main>
<script>
// draws each mark into a 16x16 canvas, shown enlarged: this is what a browser tab gets
for (const c of document.querySelectorAll('canvas[data-src]')) {{
  const img = new Image();
  img.onload = () => c.getContext('2d').drawImage(img, 0, 0, 16, 16);
  img.src = c.dataset.src;
}}
</script>
</body>
</html>
'''
write("index.html", page)
