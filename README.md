# abarow logosu

[abarow](https://abarow.com) logosu: SVG dosyaları, favicon, GitHub profil resmi ve bunları üreten betik.

Logo, üzerinde iki satır hâlinde "aba" ve "row" yazan yeşil bir kahve kupasıdır. Ad kupanın üstünde yazdığı için ayrı bir yazı logosu yoktur. Renkler ve yazı tipi abarow.com'un başlık stilidir: harfler Bricolage Grotesque ExtraBold'dan çizgiye çevrilmiştir, SVG dosyaları yazı tipine ihtiyaç duymaz.

| Renk | Değer |
|---|---|
| Yeşil (açık zeminde kupa) | `#0b6b4f` |
| Yumuşak yeşil (koyu zeminde kupa) | `#2c8a6a` |
| Kâğıt (yazı, açık zemin) | `#f5f4ef` |
| Koyu zemin | `#0f1113` |

## Dosyalar

| Dosya | Kullanım |
|---|---|
| `abarow-isaret.svg` | Logo. Görüntüleyenin açık ya da koyu tema tercihine göre yeşilin tonunu kendisi seçer. |
| `abarow-logo-acik-zemin.svg` | Açık zemin için sabit sürüm (`#0b6b4f`). |
| `abarow-logo-koyu-zemin.svg` | Koyu zemin için sabit sürüm (`#2c8a6a`). |
| `abarow-isaret-tek-renk.svg`, `abarow-logo-tek-renk.svg` | Tek renk (`currentColor`); harfler kupada boşluk olarak kalır. |
| `favicon.svg`, `favicon.ico` | Tarayıcı sekmesi. |
| `apple-touch-icon.png` | Telefon ana ekranı, 180×180, kâğıt rengi zemin. |
| `github-avatar.png` | GitHub kuruluş profil resmi, 1024×1024, arka planı şeffaf. |
| `ilk-tasarim.png` | İlk logonun yapay zekâyla çizilmiş hâli (tarihçe). |

## Yeniden üretmek

```
pip install fonttools pillow
python kaynak/build.py .
```

Ölçüler, renkler ve yazının boyutu `kaynak/build.py` dosyasının başındadır.

## Lisans

Dosyalar [Apache License 2.0](LICENSE) ile lisanslıdır. Lisans, abarow adını ve logosunu marka olarak kullanma izni vermez (madde 6). `fonts/BricolageGrotesque96pt-ExtraBold.ttf`, [SIL Open Font License 1.1](fonts/OFL-Bricolage.txt) ile lisanslıdır.

---

The [abarow](https://abarow.com) logo: a green coffee mug with the name written on it in two lines, "aba" over "row", in the colours and type of abarow.com. SVG files, favicon, GitHub profile picture and the script that builds them (`python kaynak/build.py .`, needs fonttools and Pillow). The letters are Bricolage Grotesque ExtraBold converted to outlines. The files are licensed under the Apache License 2.0, which grants no permission to use the abarow name or logo as a trademark (section 6).
