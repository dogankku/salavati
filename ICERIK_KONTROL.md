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

## Derleme ile düzeltme ve genişletme (Aralık 2026)

Asıl kaynak olan Kul İhvânî derlemesi (`kaynak/derleme.txt`, yaklaşık 200 kayıt) bulundu. `tools/derleme_ayristir.py` kayıtları başlık, açıklama, okunuş ve mânâ alanlarına ayırır; `tools/derleme.py` eşleştirmeyi ve eklemeyi yapar.

- Daha önce Latin okunuştan yeniden çevrilen mânâların bulunabilenleri derlemedeki asıl mânâlarla değiştirildi: Dessûkî (2), Nablûsî (3), Bütün Peygamberlere (8), Nureddin Şevnî (12), Bedevî (17), Geylânî Kübrâ (30), 31, 38, 39, Fethiyye, Teslimât.
- Fethiyye ve Teslimât derlemedeki tam metinleriyle (daha fazla satır ve mânâ) güncellendi.
- **Düzeltme:** Önceki turda 14. salavata verilen “Hasan-ı Basrî” başlığı yanlıştı; derlemeye göre bu metin Muhammed Şemseddin el-Hanefî’ye aittir. Hasan-ı Basrî’nin salavatı ayrı bir metin olarak eklendi.
- Derlemedeki 87 yeni salavat eklendi (toplam 44 → 131). Aynı salavatın tekrarlanan kayıtları birleştirildi; her yeni salavatın hangi derleme kayıtlarından geldiği `kaynak_no` alanında durur.
- Alınmayan kayıtlar: 77 ve 78 (yalnızca hadis, salavat metni yok), 163–165 (kısa kalıp ifadeler), 187 (Risale-i Nur’dan Türkçe metin), 188 (derleyicinin kendi Türkçe duası), 158 (diğer kayıtların birleşimi).
- Derlemede kesme işaretleri ve tırnaklar “?” olarak bozulmuştu; harf arasındakiler kesme işaretine çevrildi.

## Hâlâ eksik olanlar

Derlemede Türkçe mânâsı verilmemiş 37 salavat var; uygulamada bunlar uyarıyla gösterilir. Mânâları eklenmedi. Eklenen Arapça metinler (8 salavat) ve kendi çevirilerim kalan salavatlarda “Sonradan tamamlandı” notuyla işaretlidir.

**Yayından önce bir hocanın eklenen Arapça metinlere ve yeniden çevrilmiş mânâlara bakması önerilir.**

- Abdüsselâm bin Meşiş Hazretleri Salavatı: Türkçe mânânın eksik kısmı, Latin okunuştan yeniden çevrilerek tamamlandı.
- İmâm-ı Alî Hazretleri Salavatı: Arapça metin sonradan eklendi; okunuş ve mânâ derlemede de yer alır.
- Bütün Peygamberlere Salavat: Kaynakta bu okunuşun yanında Hz. Ali’nin salavatının mânâsı yer alıyordu; o salavat ayrı olarak eklendi.
- Rüyada Hz. Peygamber'i Gördüren Salavat: Arapça metin sonradan eklendi; okunuş ve mânâ derlemeyle uyumludur.
- Evvelîn ve Âhirîn Salavatı: Türkçe mânâ kaynakta yoktu; Latin okunuştan yeniden çevrildi.
- Salât-ı Nûri'l-Kıyâmet: Arapça metin sonradan eklendi; okunuş derlemeyle doğrulandı.
- Muhammed Şemseddin el-Hanefî Salavatı (2): Türkçe mânânın eksik kısmı, Latin okunuştan yeniden çevrilerek tamamlandı.
- Seyyid Ahmed el-Bedevî Hazretleri Salavatı (1): Arapça metin sonradan eklendi; okunuş derlemeyle doğrulandı.
- Gâyâtü’l-Hayrât — Şeyhü’l-Hazin Hazretleri Salavatı: Türkçe mânâ kaynakta yoktu; Latin okunuştan yeniden çevrildi.
- Gâyâtü’l-Hayrât — Şeyhü’l-Hazin Hazretleri Salavatı: Okunuşta her kıta kaynakta iki kez yazılmıştır; mânâ her kıtayı bir kez verir.
- Salavat-ı Şerife: Türkçe mânâ kaynakta yoktu; Latin okunuştan yeniden çevrildi.
- Salavat-ı Şerife: Mânâ isimlerin topluca çevirisidir; okunuştaki birkaç kelime kaynakta bozuk yazıldığı için çevrilmemiştir.
