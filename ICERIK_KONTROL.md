# İçerik kontrol raporu

Ham veri (`kaynak/salavats_ham.json`) bir PDF'ten aktarılmış ve aktarımda metinler birbirine karışmıştı. `tools/build_data.py` betiği bu dosyayı okuyup her düzeltmeyi açıkça uygulayarak `salavatlar.json` ve uygulamanın kullandığı `salavatlar.js` dosyasını üretir.

Yeniden üretmek için: `python3 tools/build_data.py kaynak/salavats_ham.json salavatlar.json salavatlar.js`

## Yapılan düzeltmeler

- Bir sonraki salavatın başlığı/girişi öncekinin mânâsının sonuna yapışmıştı (ör. 4. salavatın sonunda “Nureddin Şevnî”). Bunlar kesildi; fazilet notları ilgili salavata “kaynak notu” olarak taşındı.
- 15, 23 ve 33. salavatlarda Latin okunuşun devamı Türkçe mânâ alanına taşmıştı; “MÂNÂSI:” işaretinden öncesi okunuşa geri alındı.
- 25 ve 35. salavatlarda mânâ alanında yalnızca okunuşun devamı vardı; okunuşa eklendi.
- 16. salavatın mânâsı 15.'nin kopyasıydı; gerçek mânâsı 17.'nin alanındaydı. Yerine taşındı.
- 11. salavatın okunuşu ve 12. salavatın mânâsı 5. salavatın kopyasıydı; yanlış metin kaldırıldı.
- Başka salavatların içine gömülü 3 salavat ayrıldı: Salâvât-ı Fethiyye (27'nin içinden), Salâvât-ı Teslimât (37'nin içinden), İbn Arabî'nin Salavât-ı Kübrâ'sı (39'un mânâsının ortasından). Toplam 39 → 44.
- Kaynaktaki girişlere göre başlıklar düzeltildi: Hasan-ı Basrî, İbn Hacer el-Heytemî, Salâtü'n-Nûri'z-Zâtî (Şâzelî), Gâyâtü'l-Hayrât, Abdülkâdir Geylânî (2), Mevlânâ Hâlid-i Bağdâdî. Anlamsız “Hazretlerinin Salavatı (36)” başlığı düzeltildi.
- 38 ve 39. salavatların Arapçası PDF'ten bozuk (harekeler kaymış, harfler bitişik) gelmişti; Latin okunuşa göre temiz harekeli Arapça yeniden yazıldı. 38'de kaynaktaki “وَعَلَى آلِهِ سَيِّدِنَا” yazımı standart “وَعَلَى آلِ سَيِّدِنَا” olarak düzeltildi. **Bir hoca/uzman gözüyle kontrol edilmesi önerilir.**
- Tekrarlı satırlardan oluşan salavatlar (Fethiyye, Teslimât, 35, 38, 39, Gâyâtü'l-Hayrât) satır satır gösterilir.
- Küçük yazım/boşluk düzeltmeleri (“’l- ” boşlukları, “!.”, yinelenen noktalar).

## Araştırmayla tamamlananlar (Aralık 2026)

Asıl derleme bulunamadığı için eksikler iki yolla tamamlandı ve her biri uygulamada “Sonradan tamamlandı” notuyla gösterilir:

- **Türkçe mânâ eklemeleri**, veride zaten bulunan Latin okunuştan yeni yapılmış çevirilerdir. Başka yayınların telifli çevirileri kopyalanmadı.
- **Eklenen Arapça metin ve okunuşlar** (4 salavat), salavat mecmualarında yaygın olan klasik metinlerdir: Hz. Ali salavatı (Kadı İyâz, eş-Şifâ), “ruhlar içinde” salavatı, Salât-ı Nûri’l-Kıyâme ve Seyyid Ahmed el-Bedevî salavatının devamı.
- Kaynakta birbirine karışmış iki çift ayrıldı: 8. sıradaki okunuş “Bütün Peygamberlere Salavat” olarak kendi mânâsını aldı, mânâsı ise yeni “İmâm-ı Alî Hazretleri Salavatı”na taşındı; 9. sıradaki mânâ “ruhlar içinde” salavatına aitti, okunuşu yeni “Evvelîn ve Âhirîn Salavatı” oldu. Toplam 42 → 44.

**Yayından önce bir hocanın, özellikle eklenen Arapça metinlere ve yeni çevirilere bakması önerilir.**

- **1. Abdüsselâm bin Meşiş Hazretleri Salavatı**: Türkçe mânânın eksik kısmı, Latin okunuştan yeniden çevrilerek tamamlandı.
- **2. İbrâhim-i Dessûkî Hazretleri Salavatı**: Türkçe mânânın eksik kısmı, Latin okunuştan yeniden çevrilerek tamamlandı.
- **3. Abdülgânî en-Nablûsî Hazretleri Salavatı**: Türkçe mânânın eksik kısmı, Latin okunuştan yeniden çevrilerek tamamlandı.
- **8. İmâm-ı Alî Hazretleri Salavatı**: Arapça metin ve okunuş, salavat mecmualarındaki yaygın metinden eklendi.
- **9. Bütün Peygamberlere Salavat**: Türkçe mânâ kaynakta yoktu; Latin okunuştan yeniden çevrildi.
- **9. Bütün Peygamberlere Salavat**: Kaynakta bu okunuşun yanında Hz. Ali’nin salavatının mânâsı yer alıyordu; o salavat ayrı olarak eklendi.
- **10. Rüyada Hz. Peygamber'i Gördüren Salavat**: Arapça metin ve okunuş, salavat mecmualarındaki yaygın metinden eklendi.
- **10. Rüyada Hz. Peygamber'i Gördüren Salavat**: Kaynakta bu mânânın yanında başka bir salavatın okunuşu yer alıyordu; o salavat ayrı olarak eklendi.
- **11. Evvelîn ve Âhirîn Salavatı**: Türkçe mânâ kaynakta yoktu; Latin okunuştan yeniden çevrildi.
- **13. Salât-ı Nûri'l-Kıyâmet**: Arapça metin ve okunuş, salavat mecmualarındaki yaygın metinden eklendi.
- **14. Nureddin Şevnî Hazretleri Salavatı (2)**: Türkçe mânâ kaynakta yoktu; Latin okunuştan yeniden çevrildi.
- **16. Hasan-ı Basrî Hazretleri Salavatı**: Türkçe mânânın eksik kısmı, Latin okunuştan yeniden çevrilerek tamamlandı.
- **18. Seyyid Ahmed el-Bedevî Hazretleri Salavatı (1)**: Arapça metin ve okunuş, salavat mecmualarındaki yaygın metinden eklendi.
- **19. Seyyid Ahmed el-Bedevî Hazretleri Salavatı (2)**: Türkçe mânâ kaynakta yoktu; Latin okunuştan yeniden çevrildi.
- **27. Gâyâtü’l-Hayrât — Şeyhü’l-Hazin Hazretleri Salavatı**: Türkçe mânâ kaynakta yoktu; Latin okunuştan yeniden çevrildi.
- **27. Gâyâtü’l-Hayrât — Şeyhü’l-Hazin Hazretleri Salavatı**: Okunuşta her kıta kaynakta iki kez yazılmıştır; mânâ her kıtayı bir kez verir.
- **30. Salâvât-ı Fethiyye**: Türkçe mânâ kaynakta yoktu; Latin okunuştan yeniden çevrildi.
- **33. Salâvâtü’l-Kübrâ — Abdülkâdir Geylânî Hazretleri**: Türkçe mânânın eksik kısmı, Latin okunuştan yeniden çevrilerek tamamlandı.
- **34. Salavat-ı Şerife**: Türkçe mânânın eksik kısmı, Latin okunuştan yeniden çevrilerek tamamlandı.
- **38. Salavat-ı Şerife**: Türkçe mânâ kaynakta yoktu; Latin okunuştan yeniden çevrildi.
- **38. Salavat-ı Şerife**: Mânâ isimlerin topluca çevirisidir; okunuştaki birkaç kelime kaynakta bozuk yazıldığı için çevrilmemiştir.
- **41. Salâvât-ı Teslimât**: Türkçe mânâ kaynakta yoktu; Latin okunuştan yeniden çevrildi.
- **42. Salavat-ı Şerife**: Türkçe mânânın eksik kısmı, Latin okunuştan yeniden çevrilerek tamamlandı.
- **43. Salavat-ı Şerife**: Türkçe mânânın eksik kısmı, Latin okunuştan yeniden çevrilerek tamamlandı.

Kalan tek bilinen eksik: 28. salavatın sonundaki “Salât-ı Nâriye” fazilet notuna karşılık gelen Salât-ı Nâriye metni derlemede yok; eklenmedi.
