# abarow-logo'ya katkı

Katkın için teşekkürler. Logonun nasıl kurulduğu ve nasıl yeniden üretildiği [README.md](README.md) dosyasında.

## Lisans

Dosyalar [Apache-2.0](LICENSE) ile lisanslıdır. Gönderdiğin katkılar da aynı lisansla projeye dahil olur (Apache-2.0 md. 5).

## Commit imzası (DCO)

Her commit bir `Signed-off-by` satırı taşır. Bu satırla katkıyı gönderme hakkın olduğunu beyan edersin ([Developer Certificate of Origin](https://developercertificate.org)).

```sh
git commit -s -m "logo: favicon çizgisi 5 birim"
```

## Adını ekleme

- **`AUTHORS`:** Katkı yapan herkes adını kendi PR'ında [AUTHORS](AUTHORS) dosyasına ekleyebilir.
- **Dosya başlığı:** Bir dosyada kayda değer değişiklik yaptıysan başlığa kendi telif satırını da ekleyebilirsin.

## Dosya başlıkları

Betikler ve ürettikleri SVG'ler şu başlıkla başlar. Yıl, dosyanın oluşturulduğu yıldır:

```python
# Copyright 2026 Mehmet ERGULCU and the abarow contributors
# SPDX-License-Identifier: Apache-2.0
```

Kurucu satırı silinmez. SVG'lerin başlığı `kaynak/build.py`'deki `HEAD`'den gelir.

## Göndermeden önce

- SVG'leri ve `index.html`'i elle değiştirme. `kaynak/build.py`'yi değiştir ve `python kaynak/build.py .` ile yeniden üret; üretilen dosyaları da commit'e ekle.
- `index.html`'i tarayıcıda açıp açık ve koyu zemine, 16 ve 32 piksellik boyutlara bak.
