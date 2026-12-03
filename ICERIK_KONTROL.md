# İçerik kontrol raporu

Ham veri (`kaynak/salavats_ham.json`) bir PDF'ten aktarılmış ve aktarımda metinler birbirine karışmıştı. `tools/build_data.py` betiği bu dosyayı okuyup her düzeltmeyi açıkça uygulayarak `salavatlar.json` ve uygulamanın kullandığı `salavatlar.js` dosyasını üretir.

Yeniden üretmek için: `python3 tools/build_data.py kaynak/salavats_ham.json salavatlar.json salavatlar.js`

## Yapılan düzeltmeler

- Bir sonraki salavatın başlığı/girişi öncekinin mânâsının sonuna yapışmıştı (ör. 4. salavatın sonunda “Nureddin Şevnî”). Bunlar kesildi; fazilet notları ilgili salavata “kaynak notu” olarak taşındı.
- 15, 23 ve 33. salavatlarda Latin okunuşun devamı Türkçe mânâ alanına taşmıştı; “MÂNÂSI:” işaretinden öncesi okunuşa geri alındı.
- 25 ve 35. salavatlarda mânâ alanında yalnızca okunuşun devamı vardı; okunuşa eklendi.
- 16. salavatın mânâsı 15.'nin kopyasıydı; gerçek mânâsı 17.'nin alanındaydı. Yerine taşındı.
- 11. salavatın okunuşu ve 12. salavatın mânâsı 5. salavatın kopyasıydı; yanlış metin kaldırıldı.
- Başka salavatların içine gömülü 3 salavat ayrıldı: Salâvât-ı Fethiyye (27'nin içinden), Salâvât-ı Teslimât (37'nin içinden), İbn Arabî'nin Salavât-ı Kübrâ'sı (39'un mânâsının ortasından). Toplam 39 → 42.
- Kaynaktaki girişlere göre başlıklar düzeltildi: Hasan-ı Basrî, İbn Hacer el-Heytemî, Salâtü'n-Nûri'z-Zâtî (Şâzelî), Gâyâtü'l-Hayrât, Abdülkâdir Geylânî (2), Mevlânâ Hâlid-i Bağdâdî. Anlamsız “Hazretlerinin Salavatı (36)” başlığı düzeltildi.
- 38 ve 39. salavatların Arapçası PDF'ten bozuk (harekeler kaymış, harfler bitişik) gelmişti; Latin okunuşa göre temiz harekeli Arapça yeniden yazıldı. 38'de kaynaktaki “وَعَلَى آلِهِ سَيِّدِنَا” yazımı standart “وَعَلَى آلِ سَيِّدِنَا” olarak düzeltildi. **Bir hoca/uzman gözüyle kontrol edilmesi önerilir.**
- Tekrarlı satırlardan oluşan salavatlar (Fethiyye, Teslimât, 35, 38, 39, Gâyâtü'l-Hayrât) satır satır gösterilir.
- Küçük yazım/boşluk düzeltmeleri (“’l- ” boşlukları, “!.”, yinelenen noktalar).

## Kaynakta eksik kalanlar (uygulamada da uyarı olarak görünür)

Bunlar ancak asıl kaynak (kitap/PDF) ile tamamlanabilir; metin uydurulmadı.

- **1. Abdüsselâm bin Meşiş Hazretleri Salavatı**: Türkçe mânânın sonu kaynakta kesik (Abdullah İbn Abbas kısmının mânâsı eksik).
- **2. İbrâhim-i Dessûkî Hazretleri Salavatı**: Türkçe mânânın sonu kaynakta kesik.
- **3. Abdülgânî en-Nablûsî Hazretleri Salavatı**: Türkçe mânânın sonu kaynakta kesik.
- **8. İmâm-ı Alî Hazretleri Salavatı**: Türkçe mânâ, Latin okunuştaki salavata değil İmâm-ı Alî’nin başka bir salavatına ait görünüyor; İmâm-ı Alî salavatının okunuşu kaynakta yok.
- **9. Rüyada Hz. Peygamber'i Gördüren Salavat**: Latin okunuş (“fi’l-evvelîn…”) ile Türkçe mânâ (“ruhlar içinde…”) farklı salavatlara ait.
- **11. Salât-ı Nûri'l-Kıyâmet**: Salât-ı Nûri’l-Kıyâmet’in okunuşu kaynakta yanlışlıkla 5. salavatın okunuşuyla değiştirilmiş; okunuş eksik.
- **12. Nureddin Şevnî Hazretleri Salavatı (2)**: Mânâ kaynakta yanlışlıkla 5. salavatın mânâsıyla değiştirilmiş; mânâ eksik.
- **14. Hasan-ı Basrî Hazretleri Salavatı**: Türkçe mânânın yalnızca ilk satırı var, devamı kaynakta eksik.
- **16. Seyyid Ahmed el-Bedevî Hazretleri Salavatı (1)**: Latin okunuşun sonu kaynakta kesik (“…Ver”).
- **17. Seyyid Ahmed el-Bedevî Hazretleri Salavatı (2)**: Türkçe mânâ kaynakta yok.
- **25. Gâyâtü’l-Hayrât — Şeyhü’l-Hazin Hazretleri Salavatı**: Türkçe mânâ kaynakta yok.
- **28. Salâvât-ı Fethiyye**: Türkçe mânâ kaynakta yok.
- **31. Salâvâtü’l-Kübrâ — Abdülkâdir Geylânî Hazretleri**: Türkçe mânânın sonu kaynakta kesik.
- **32. Salavat-ı Şerife**: Türkçe mânânın sonu kaynakta kesik.
- **36. Salavat-ı Şerife**: Türkçe mânâ kaynakta yok.
- **39. Salâvât-ı Teslimât**: Türkçe mânâ kaynakta yok.
- **40. Salavat-ı Şerife**: Türkçe mânâ ilk dört satırı kapsıyor; devamı kaynakta eksik.
- **41. Salavat-ı Şerife**: Üçüncü satırın (“imâmü ehli’l-cenneti…”) mânâsı kaynakta eksik.

Ayrıca: 28. salavatın sonunda “Salât-ı Nâriye” için bir fazilet notu vardı ama Salât-ı Nâriye'nin kendi metni kaynakta yok; not kaldırıldı. 9. salavatın sonundaki “Ebu Bekir (r.a.)'ın rivâyet ettiği salâvât:” girişinin hangi salavata ait olduğu belirsiz olduğundan kaldırıldı.
