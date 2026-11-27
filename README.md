<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="abarow-logo-koyu-zemin.svg">
    <img src="abarow-logo-acik-zemin.svg" alt="abarow" width="360">
  </picture>
</p>

# abarow-logo

[abarow](https://abarow.com) logosu: SVG dosyaları, favicon, GitHub profil resmi ve bunları üreten betikler.

İşaret, kahve kupasından yükselen bir A harfidir. A aynı zamanda yukarı bakan bir oktur. A ve kupa aynı ince çizgiyle çizilir: 64 birimlik ızgarada 3 birim. Kupanın ağzı A'nın ara çizgisidir. Yazı, Bricolage Grotesque 600'ün çizgiye çevrilmiş hâlidir; yazı tipi yüklü olmasa da logo aynı görünür. Küçük harflerin üst hizası kupanın ağzıyla, taban çizgisi kupanın dibiyle aynı hizadadır.

Hepsini bir arada görmek için `index.html`'i tarayıcıda açın: açık ve koyu zemin, küçük boyutlar, tek renk ve renkler.

## Dosyalar

| Dosya | Ne için |
|---|---|
| `abarow-logo-acik-zemin.svg` | İşaret ve yazı, açık zemin için. |
| `abarow-logo-koyu-zemin.svg` | İşaret ve yazı, koyu zemin için. |
| `abarow-logo-tek-renk.svg` | İşaret ve yazı, tek renk. Fatura, kaşe, fiş yazıcısı ve tek renk baskı için. |
| `abarow-isaret.svg` | Yalnız işaret: uygulama ikonu, profil resmi, sosyal medya. |
| `abarow-isaret-tek-renk.svg` | Yalnız işaret, tek renk. |
| `favicon.svg` | Tarayıcı sekmesi ve 32 pikselin altındaki boyutlar: çizgiler daha kalın (4,5 birim), boşluk daha az. |
| `github-avatar.png` | GitHub kuruluş profil resmi, 1024×1024, koyu zemin. |
| `ilk-tasarim.png` | Logonun yapay zekâyla çizilmiş ilk hâli. Sadeleştirilmiş logo bundan çıktı. |

Tek renk dosyalar `currentColor` kullanır: sayfaya gömüldüğünde yazının rengini alır, tek başına açılınca siyahtır.

## Renkler

| Renk | Kod | Nerede |
|---|---|---|
| Kod | `#1b93b5` | A ve ok |
| Kahve | `#b5742f` | kupa |
| Yazı, açık zemin | `#16181d` | |
| Yazı, koyu zemin | `#e7e9ec` | |

İki renk de açık (`#f5f4ef`) ve koyu (`#0f1113`) zeminde 3:1'in üstünde kontrast verir.

## Yeniden üretmek

SVG'ler ve `index.html` elle değil, betikle yazılır. Çizgi kalınlığı, renk ya da ölçü `kaynak/build.py`'de değiştirilir:

```sh
python kaynak/build.py .
```

Yazının çizgisi `kaynak/wordmark.json`'dadır. Yazı tipini, kalınlığı ya da harf aralığını değiştirmek için yeniden çıkarın (fontTools ve uharfbuzz gerekir: `pip install fonttools brotli uharfbuzz`):

```sh
python kaynak/wordmark.py fonts/bricolage-grotesque-500-800-normal-latin.woff2 kaynak/wordmark.json 600 24 -30
```

Argümanlar sırasıyla ağırlık, optik boyut ve harf aralığıdır (yazı tipi birimi).

`github-avatar.png` betikle üretilmez: 1024×1024 koyu (`#0f1113`) zeminin ortasına 700 piksel boyunda konmuş `favicon.svg`'nin tarayıcıda alınmış ekran görüntüsüdür.

## Lisans

Dosyalar [Apache License 2.0](LICENSE) ile lisanslıdır. Lisans, abarow adını ve logosunu marka olarak kullanma izni vermez (Apache-2.0 md. 6).

`fonts/` altındaki Bricolage Grotesque, [SIL Open Font License 1.1](fonts/OFL.txt) ile lisanslıdır.

Katkı kuralları [CONTRIBUTING.md](CONTRIBUTING.md) dosyasında.

Copyright 2026 Mehmet ERGULCU and the abarow contributors

## English

The [abarow](https://abarow.com) logo: SVG files, favicon, GitHub profile picture and the scripts that build them. The mark is an A (also an upward arrow) rising from a coffee mug, both drawn with the same thin stroke. The wordmark is Bricolage Grotesque 600 converted to outlines. Open `index.html` to see every variant. Rebuild with `python kaynak/build.py .`. The files are licensed under the Apache License 2.0, which grants no permission to use the abarow name or logo as a trademark (section 6).
