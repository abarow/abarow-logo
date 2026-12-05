# abarow logosu

[abarow](https://abarow.com) logosu: SVG dosyaları, favicon, GitHub profil resmi ve bunları üreten betik.

Logo, üzerinde iki satır hâlinde "aba" ve "row" yazan mavi bir kahve kupasıdır. Ad kupanın üstünde yazdığı için ayrı bir yazı logosu yoktur. Harfler Outfit ExtraBold yazı tipinden çizgiye çevrilmiştir; SVG dosyaları yazı tipine ihtiyaç duymaz.

| Renk | Değer |
|---|---|
| Mavi (kupa) | `#0b6bcb` |
| Beyaz (yazı) | `#ffffff` |
| Lacivert (koyu zemin) | `#10243a` |

## Dosyalar

| Dosya | Kullanım |
|---|---|
| `abarow-isaret.svg` | Logo: mavi kupa, beyaz yazı. Açık ve koyu zeminde aynı dosya kullanılır. |
| `abarow-isaret-tek-renk.svg` | Tek renk (`currentColor`); harfler kupada boşluk olarak kalır. |
| `favicon.svg`, `favicon.ico` | Tarayıcı sekmesi; kenar boşluğu daha dar. |
| `apple-touch-icon.png` | Telefon ana ekranı, 180×180, beyaz zemin. |
| `github-avatar.png` | GitHub kuruluş profil resmi, 1024×1024, lacivert zemin. |
| `abarow-logo-acik-zemin.svg`, `abarow-logo-koyu-zemin.svg`, `abarow-logo-tek-renk.svg` | Eski dosya adları; bağlantı veren sayfalar bozulmasın diye durur. İçerikleri `abarow-isaret` dosyalarıyla aynıdır. |
| `ilk-tasarim.png` | Önceki logonun yapay zekâyla çizilmiş ilk hâli (tarihçe). |

## Yeniden üretmek

```
pip install fonttools pillow
python kaynak/build.py .
```

Ölçüler, renkler ve yazının boyutu `kaynak/build.py` dosyasının başındadır.

## Lisans

Dosyalar [Apache License 2.0](LICENSE) ile lisanslıdır. Lisans, abarow adını ve logosunu marka olarak kullanma izni vermez (madde 6). `fonts/Outfit-ExtraBold.ttf`, [SIL Open Font License 1.1](fonts/OFL-Outfit.txt) ile lisanslıdır.

---

The [abarow](https://abarow.com) logo: a blue coffee mug with the name written on it in two lines, "aba" over "row". SVG files, favicon, GitHub profile picture and the script that builds them (`python kaynak/build.py .`, needs fonttools and Pillow). The letters are Outfit ExtraBold converted to outlines. The files are licensed under the Apache License 2.0, which grants no permission to use the abarow name or logo as a trademark (section 6).
