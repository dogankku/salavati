# Salavât-ı Şerîfe

Latin okunuşu ve Türkçe mânâsıyla 131 salavat-ı şerife (Kul İhvânî derlemesinden). Tek sayfalık, kurulum gerektirmeyen bir web uygulaması.

- Tesbih sayacı (33'lük tur), günlük/haftalık hedef
- Okundu işareti ve ilerleme
- Türkçe karakterlere duyarsız arama (â/a, ı/i)
- Gece modu, yazı boyutu, bölümleri gizleme
- Bağlantı ile salavat açma: `oku.html#24` (eski `index.html#24` bağlantıları yönlendirilir)
- Yazı tipleri (`fonts/`) ve Lenis (`vendor/`) depoda; dış CDN'e bağlı değil, çevrimdışı da açılır
- Tüm kayıtlar tarayıcıda (localStorage) tutulur

Dosyalar: `index.html` (tanıtım sayfası: kaydırdıkça 33 boncuklu tesbih kendini çeker), `oku.html` (okuyucu uygulama), `salavatlar.js` / `salavatlar.json` (veri), `tools/build_data.py` (kaynak/ altındaki ham veriden ve derlemeden temiz veriyi üretir), `ICERIK_KONTROL.md` (içerik düzeltmeleri ve eksikler).

Tasarım, [Scrolltide AI Studio](https://github.com/scrolltide/ai-studio-skill) house-style kurallarına göre: taş rengi zemin, tek vurgu rengi (Ravza yeşili), Inter + Instrument Serif + JetBrains Mono, "drawn path" kaydırma deseni.
