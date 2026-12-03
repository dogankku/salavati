"""Derlemede Türkçe mânâsı verilmemiş salavatların Latin okunuştan yapılmış çevirileri (Aralık 2026).

Anahtarlar, tools/derleme.py'nin verdiği salavat id'leridir. Her çeviri uygulamada
“Sonradan tamamlandı” notuyla gösterilir; YAKLASIK listesindekilerde ek uyarı vardır.
"""

NOT = "Türkçe mânâ derlemede yoktu; Latin okunuştan yeniden çevrildi."
YAKLASIK_NOT = "Tasavvufi terimler yoğun ya da okunuş kaynakta bozuk olduğu için çeviri yaklaşıktır; kontrol önerilir."

E = "Efendimiz Muhammed’e"

CEVIRI = {
    54: "\n".join([
        "Allah’ım! Peygamber Muhammed’e, salâtından hiçbir şey kalmayıncaya kadar salât ve selâm eyle.",
        "Peygamber Muhammed’e, bereketlerinden hiçbir şey kalmayıncaya kadar bereket ver.",
        "Peygamber Muhammed’e, rahmetinden hiçbir şey kalmayıncaya kadar rahmet eyle."]),
    61: f"Allah’ım! {E} göklerin ve yerin dolusu ve yüce Arş’ın dolusu salât eyle.",
    63: "\n".join(f"Allah’ım! {E} ve âline {x} salât eyle." for x in [
        "yarattıkların adedince", "yarattıklarının dolusunca", "her şeyin adedince", "her şeyin dolusunca",
        "Kitabının saydığı şeyler adedince", "Kitabının saydığı şeylerin dolusunca",
        "ilminin kuşattığı şeyler adedince", "ilminin kuşattığı şeylerin dolusunca"]),
    64: ("Allah’ım! İhsan meydanında iman atlarını salıveren ve kerem rüzgârlarını cennet bahçelerine gönderen "
         f"{E} salât eyle; Muhammed’in âline de salât ve selâm eyle."),
    65: ("Allah’ım! Küfür ve azgınlık fırkalarını dağıtan, şeytanın ve kötü arkadaşın (karîn) azgın ordularını "
         f"perişan eden {E} salât eyle; Muhammed’in âline de salât ve selâm eyle."),
    66: ("Allah’ım! Hakkı bâtıldan ayırmanın ve Furkân’ın sahibi, rahmet yağmurunu toplayan ve onu Kur’an semâsından "
         f"indiren {E} salât eyle; Muhammed’in âline de salât ve selâm eyle."),
    67: "\n".join([
        f"Allah’ım! Kıyamet meydanlarında {E} salât eyle.",
        f"Allah’ım! Kıyamet ve büyük felâket koptuğu vakit {E} salât eyle.",
        f"Allah’ım! {E} kınanmaktan uzak, hâlis bir salât eyle.",
        f"Allah’ım! {E} (okuyanı) selâmete ulaştıran bir salât eyle.",
        f"Allah’ım! {E} ikram ehlinin üzerine taşan bir salât eyle.",
        f"Allah’ım! Her vakitte ve her anda {E} salât eyle.",
        f"Allah’ım! Her zamanda ve her mekânda {E} salât eyle.",
        f"Allah’ım! Her dil ve her gönülle {E} salât eyle.",
        f"Allah’ım! Her hikmet ve beyân ortaya çıktığında {E} salât eyle.",
        f"Allah’ım! Aziz Kitabın sahibi ve Furkân’ın taşıyıcısı {E} salât eyle.",
        f"Allah’ım! {E} “ol” ile “oldu” arasını kuşatan bir salât eyle.",
        "Nebîlerden, sıddıklardan, şehidlerden ve sâlihlerden olan; kıble, emân, kitap ve mîzan ehli bütün "
        "kardeşlerine de salât eyle. Ey Hannân, ey Mennân! Habîbin ve Nebîn Muhammed’in –ona salât ve selâm olsun– "
        "ümmetini bağışla.",
        "Onları cennetlere yerleştir; onlara ihsan eyle, ey ihsanın sahibi. Rahmetinle onları rızâna, rıdvanına, "
        "rahmetine ve mağfiretine dâhil et; onları şeytandan ve ateşlerden koru. Rahmetinle, ey merhametlilerin en "
        "merhametlisi!"]),
    68: "\n".join([
        f"Allah’ım! {E} onun nuruna ulaşan bir salât eyle.",
        f"Allah’ım! {E} onun zikrine ve zikredilene bitişik bir salât eyle.",
        f"Allah’ım! {E} onun ferahını ve sevincini bir araya getiren bir salât eyle.",
        f"Allah’ım! {E} onun Tûr’unu ve surunu kuşatan bir salât eyle.",
        f"Allah’ım! {E} onun gönül ehlinin kalplerini nurlandıran bir salât eyle.",
        f"Allah’ım! {E} onun gizli kalmış yönlerini açan bir salât eyle.",
        "Nebîlerden ve velîlerden olan bütün kardeşlerine de; onun geçişleri ve yürüyüşleri adedince, su ve "
        "temizliği, nur ve zuhuru adedince salât eyle; onları onun işlerine kavuştur, ey merhametlilerin en "
        "merhametlisi!"]),
    69: f"Allah’ım! {E} her zerre adedince binlerce kere bin defa salât eyle.",
    70: "\n".join([
        f"Allah’ım! Öncekiler arasında {E} ve âline salât ve selâm eyle.",
        f"Allah’ım! Sonrakiler arasında {E} ve âline salât ve selâm eyle.",
        f"Din gününe kadar mele-i a‘lâda (en yüce topluluk içinde) {E} ve âline salât ve selâm eyle."]),
    71: "\n".join(f"Allah’ım! Sözümüzün {x} {E} salât eyle." for x in ["başında", "ortasında", "sonunda"]),
    72: "\n".join(f"Allah’ım! {x} {E} ve âline salât ve selâm eyle." for x in [
        "Bildiğin şeyler adedince", "Bildiğin şeylerin ağırlığınca", "Bildiğin şeylerin dolusunca"]),
    73: ("Allah’ım! Efendimiz Muhammed’e, âline ve ashâbına; Kur’an’ın tamamındaki harfler adedince harf harf, ve "
         "her harf adedince binlerce binlerce salât ve selâm eyle."),
    79: ("Allah’ım! Öncekiler ve sonrakiler arasında ve din gününe kadar mele-i a‘lâda Efendimiz Muhammed’e ve "
         "Efendimiz Muhammed’in âline salât eyle."),
    87: f"Allah’ım! {E} Sana rızâ, onun hakkına da edâ olacak bir salât eyle.",
    88: ("Allah’ım! Efendimiz Muhammed’e, âline ve ashâbına salât ve selâm eyle. Ey darlık anında dayanağım, ey "
         "sıkıntı anında yardımcım, ey her musibette bekçim, ey her belâda koruyucum! Muhammed’e, âline ve bütün "
         "resullere salât eyle. Hamd, âlemlerin Rabbi Allah’adır."),
    89: ("Allah’ım! Efendimiz Muhammed’e ve Efendimiz Muhammed’in âline salât eyle; ona ve onlara bereket ve selâm "
         "ver. Tasadan ve hüzünden, korkaklıktan ve cimrilikten, acizlikten ve tembellikten, borcun ağır basmasından "
         "ve insanların kahrından Allah’a sığınırım."),
    90: "\n".join([
        "Rahmân ve Rahîm olan Allah’ın adıyla.",
        "Allah’ım! Peygamber Muhammed’e; hayırlılardan ona salât edenler adedince, kötülerden ona salât etmeyenler "
        "adedince, yağmurların damlaları adedince, ağaçların yaprakları adedince, seher vakitlerinde istiğfar "
        "edenlerin nefesleri adedince, olmuş ve Kahhâr olan Allah’ın huzurunda haşir gününe kadar olacak her şey "
        "adedince salât eyle. Gece ile gündüz birbirini izledikçe ona salât eyle; gece ile gündüz değiştikçe ve iki "
        "kutup yıldızı (Ferkadân) birbirini takip ettikçe, denizlerin dalgaları adedince, kumlar ve çöller adedince "
        "ona salât eyle. Onun ruhuna ve ehl-i beytinin ruhlarına tahiyye ve selâm ulaştır; bütün nebîlere ve "
        "resullere de salât eyle. Hamd, âlemlerin Rabbi Allah’adır.",
        "Allah’ım! Muhammed’e ve Muhammed’in âline her zerre adedince binlerce kere bin defa salât eyle.",
        "Allah’ım! Peygamber Muhammed’e, âline ve ashâbına salât ve selâm eyle. Rabbimiz, meleklerin ve Ruh’un Rabbi "
        "pek münezzeh ve pek mukaddestir. Rabbim, bağışla, merhamet et ve bildiğin (kusurlarımızdan) geç; şüphesiz "
        "Sen en aziz ve en kerîm olansın. Âmin."]),
    91: ("Allah’ım! Nurlarının denizi, sırlarının madeni, inâyetinin gözü, hidayetinin güneşi, memleketinin gelini, "
         "velâyetinin emniyeti, muhabbetinin dili, huzurunun imamı, yarattıklarının en hayırlısı ve yarattıkların "
         "içinde Sana en sevgili olan; kulun, Habîbin ve Resulün, kendisiyle nebîleri ve resulleri sona erdirdiğin "
         "ümmî Peygamber Muhammed’e salât eyle. Göklerde ve yerlerde bulunan mukarrab meleklerine de salât eyle. Allah "
         "Teâlâ’nın rızası hepsinin üzerine olsun. Rahmetinle, ey merhametlilerin en merhametlisi! Hamd, âlemlerin "
         "Rabbi Allah’adır."),
    94: ("Allah’ım! Efendimiz Muhammed’e ve Efendimiz Muhammed’in âline öyle bir salât ve selâm eyle ki onunla bizi "
         "bütün mihnetlerden, hakaretlerden, korkulardan ve belâlardan kurtarasın; onunla bizi bütün fitnelerden, "
         "hastalıklardan, âfetlerden ve dertlerden selâmete çıkarasın; onunla bizi bütün ayıplardan ve kötülüklerden "
         "temizleyesin; onunla bütün günahlarımızı bağışlayasın ve bütün hatalarımızı silesin; onunla istediğimiz "
         "bütün ihtiyaçları karşılayasın; onunla bizi katında en yüksek derecelere yükseltesin; onunla bizi hayatta ve "
         "ölümden sonra bütün hayırlarda en son gayelere ulaştırasın. Ey Rabbim! Ey Allah’ım! Ey duaları kabul eden! "
         "Rahmetinle, ey merhametlilerin en merhametlisi; Muhammed’in, âlinin ve bütün ashâbının hürmetine bize "
         "merhamet et, bize merhamet et."),
    95: ("Allah’ım! Öncekiler arasında Efendimiz ve Peygamberimiz Muhammed’e salât ve selâm eyle; sonrakiler arasında "
         "Efendimiz ve Peygamberimiz Muhammed’e salât ve selâm eyle; din gününe kadar mele-i a‘lâda Efendimiz ve "
         "Peygamberimiz Muhammed’e salât ve selâm eyle; her vakitte ve her anda Efendimiz ve Peygamberimiz Muhammed’e "
         "salât ve selâm eyle. Bütün nebîlere ve resullere, mukarrab meleklerine, sâlih kullarına, göklerde ve yerlerde "
         "bulunan bütün itaat ehline de salât ve selâm eyle. Bize merhamet et ve bizi onlarla birlikte haşret; "
         "rahmetinle, ey merhametlilerin en merhametlisi! Hamd, âlemlerin Rabbi Allah’adır."),
    96: ("Allah’ım! Sırrı örtülü zâtî tecelliye, coşkun ve bol yağmura, gizli kemâle; lâhût âleminin cemâline ve "
         "nâsût âleminin visâline; Hakk’ın tecellisine, hiç kesilmeyen bir yayılış içinde ezelî insanın sevgilisi "
         "olana, nâsût âleminde en yakın vuslatın sahibine salât, selâm ve bereket eyle. Allah’ım! Onunla, ondan, "
         "onun içinde ve onun üzerine salât eyle; âline ve ashâbına da salât eyle ve tam bir teslimle selâm ver."),
    97: "\n".join([
        "Allah’ım! Salâvâtlar devam ettikçe Muhammed’e salât eyle;",
        "bereketleri devam ettikçe Muhammed’e salât eyle;",
        "cesetler içinde Muhammed’in cesedine salât eyle;",
        "ruhlar içinde Muhammed’in ruhuna salât eyle;",
        "kabirler içinde Muhammed’in kabrine salât eyle;",
        "topraklar içinde Muhammed’in toprağına salât eyle;",
        "bütün nebîlere ve resullere de salât eyle. Hamd, âlemlerin Rabbi Allah’adır."]),
    99: ("Allah’ım! Ey bu eksiksiz davetin ve kılınacak namazın Rabbi! Muhammed’e vesileyi, fazileti ve yüksek "
         "dereceyi ver; onu kendisine vaat ettiğin Makâm-ı Mahmûd’a ulaştır. Şüphesiz Sen vaadinden dönmezsin."),
    101: ("Allah’ım! Ümmî Nebî, Habîb, kadri yüce ve şânı büyük olan Efendimiz ve Mevlâmız Muhammed’e; âline, "
          "ashâbına, evlâdına, zevcelerine, zürriyetine, ehl-i beytine, damatlarına, ensarına, taraftarlarına, onu "
          "sevenlere ve ümmetine; onlarla birlikte bize ve bütün mü’min erkeklere, mü’min kadınlara, Müslüman "
          "erkeklere ve Müslüman kadınlara salât ve selâm eyle."),
    102: "\n".join([
        "Allah’ım! Seni vesile ediniyorum, Sana yöneliyorum, Senden istiyorum; Sende –Senden başka hiç kimsede değil– "
        "gönlüm var. Senden başkasından istemem, Senden de Sen’den başkasını talep etmem.",
        "Allah’ım! Bunun kabulü için de en büyük vesile, en yüce fazilet, en yakın Habîb, Mevlâ olan velî, seçilmiş "
        "safî, beğenilmiş Nebî Muhammed’i –Allah ona salât ve selâm etsin– vesile ediniyorum.",
        "Onun hürmetine, ona ebedî, sermedî, ezelî, ilâhî, kayyûmî, dâimî ve rabbânî bir salâtla salât etmeni "
        "istiyorum; öyle ki bütün bunlarda bana Senden başkasını göstermesin, tıpkı beni onun zâtını tanımada fânî "
        "kıldığın gibi. Buna güç yetiren Sensin. Güç ve kuvvet ancak yüce ve azîm olan Allah’ladır."]),
    110: "\n".join([
        "Allah’ım! Ümmî Peygamber Efendimiz Muhammed’e ve âline salât ve selâm eyle.",
        "Allah’ım! Gece ile gündüz değiştikçe, iki asır birbirini takip ettikçe, gece ile gündüz yenilendikçe ve iki "
        "kutup yıldızı (Ferkadân) birbirini karşıladıkça Efendimiz Muhammed’e salât eyle. Onun ruhuna ve ehl-i "
        "beytinin ruhlarına bizden tahiyye ve selâm ulaştır; ona ve onlara rahmet, bereket ve pek çok selâm eyle."]),
    111: f"Allah’ım! İlminin kuşattığı ve kelâmının ulaştığı şeyler adedince {E} salât ve selâm eyle.",
    113: "\n".join([
        "Rahmân ve Rahîm olan Allah’ın adıyla.",
        "Allah’ım! En yüce Vechinin nurundan, ebedî, dâim, bâkî ve sonsuz olarak Nebîn ve Resulün Muhammed’in kalbine "
        "yazılmış en büyük isminle Senden istiyorum.",
        "Ehad olan birliğiyle tek olan; nicelik ve sayı birliğinden yüce, her “bir”den münezzeh olan en büyük isminle "
        "ve “Bismillâhirrahmânirrahîm. De ki: O Allah birdir. Allah Samed’dir. Doğurmamış ve doğurulmamıştır. Hiçbir "
        "şey O’na denk değildir.” hakkı için Senden istiyorum ki: varlık hayatının sırrı ve her mevcudun en büyük "
        "sebebi olan Efendimiz Muhammed’e öyle bir salât edesin ki kalbimde imanı sabitlesin, bana Kur’an’ı "
        "ezberletsin, ondan âyetleri bana anlatsın; onunla bana cennetlerin nurunu, Naîm’in nurunu ve kerîm Vechine "
        "bakmanın nurunu açsın. Âline ve ashâbına da salât ve selâm eyle."]),
    115: "\n".join([
        "Rahmân ve Rahîm olan Allah’ın adıyla. “Şüphesiz Allah ve melekleri Peygamber’e salât ederler. Ey iman "
        "edenler! Siz de ona salât edin ve tam bir teslimiyetle selâm verin.” (Ahzâb, 56)",
        "Allah’ım! Ceberût sırlarının yarılmasına ve rahmânî nurlarının fışkırmasına sebep kıldığın zâta salât ve "
        "selâm eyle. O, rabbânî huzurun nâibi ve zâtî sırlarının halifesi oldu. O, Samed Zâtının ehadiyetinin "
        "yâkutu ve ezelî sıfatlarının tecelli ettiği aynadır. Seninle ve Senden olarak Senin perden ve gaybının "
        "sırlarından bir sır oldu; onunla yarattıklarının çoğundan perdelendin. O, tılsımlı hazine ve coşkun, dolu "
        "denizdir.",
        "Allah’ım! Katındaki itibarı ve Sana olan kerameti hürmetine Senden istiyoruz: Bedenlerimizi onun işleriyle, "
        "kulaklarımızı onun sözleriyle, kalplerimizi onun nurlarıyla, ruhlarımızı onun sırlarıyla, şahıslarımızı "
        "onun hâlleriyle, iç âlemimizi onun muamelesiyle, bâtınımızı onun müşahedesiyle, gözlerimizi onun cemâlinin "
        "nurlarıyla ve amellerimizin sonunu onun rızasıyla doldur. Ta ki Seni onunla, onu da Seninle görelim; iki "
        "huzurda iki huzur adına nâib olayım ve ikisiyle ikisine delil olayım.",
        "Allah’ım! Senden istiyoruz ki ona, onun yüksek makamına ve büyük kadrine yaraşır bir salât ve selâm edesin; "
        "bu ikisiyle beni onda topla; ikisinin hâlis sevgisiyle beni Sana yaklaştır; ikisi sebebiyle bana takva "
        "ehlinin esintisini ulaştır ve bana ikisinden safâ ehlinin ihsanını ver. Çünkü o korunmuş sır ve saklı "
        "eşsiz cevherdir. O, gizli hazinelerinin sedeflerini içinde barındıran yâkut ve bilinenlerinin çeşitlerinin "
        "seçildiği gaybdır. Senin gaybından bir gayb ve rubûbiyet sırrından bir bedel oldu; böylece kendisiyle Sana "
        "delil getirdiğimiz bir mazhar oldu. Nasıl öyle olmasın ki Sen bunu muhkem Kitabında “Sana biat edenler "
        "ancak Allah’a biat etmektedirler” (Fetih, 10) sözünle bize haber verdin. Bununla şüphe bizden kalktı ve "
        "uyanıklık hâsıl oldu.",
        "Allah’ım! Bizim Sana delilimizi onunla, Seninle muamelemizi de ona uymanın nurlarıyla kıl.",
        "Allah’ım! Uyulacak önderler kıldığın, kalplerini hidayet kandilleri yaptığın, ağyâr köleliğinden ve "
        "kirlerin bulaşığından temizlenmiş, kalplerinden mânâ incileri zuhur edip söz ehline tahkik gerdanlığı "
        "yapılan; ezelî kudretinle seçtiğin, seçilmiş Nebîn’in ashâbı olan ve dinine yardım için razı olduğun "
        "hayırlı efendilerden razı ol.",
        "Allah’ım! Onlara, âilelerine, aşiretlerine ve izlerini takip edenlere rızanı kat kat artır.",
        "Allah’ım! Bizi, anne babalarımızı, şeyhlerimizi, Allah için kardeşlerimizi ve bütün mü’min erkek ve "
        "kadınları, Müslüman erkek ve kadınları, onlardan itaat edenleri ve günah yükü taşıyanları bağışla."]),
    116: ("Allah’ım! Onunla düğümümü çözeceğin, sıkıntımı gidereceğin ve ihtiyacımı karşılayacağın bir salâtla "
          "Efendimiz Muhammed’e, âline ve ashâbına salât ve selâm eyle."),
    117: "\n".join([
        "Rahmân ve Rahîm olan Allah’ın adıyla.",
        "Allah’ım! Künhün (özün özünün) zâtına salât eyle;",
        "künh tecellilerinin yönelişlerinin kıblesi, künh içinde künhün ta kendisi olan;",
        "künhün künhünün kemâl hakikatlerini kendinde toplayan;",
        "künh ile künh içinde kâim olan (zâta);",
        "künhünün sonu künhten başka olmayan bir salâtla. Âline de künhten künhe yaraştığı şekilde salât ve selâm "
        "eyle.",
        "Allah’ım! Senin ta kendin olan, Senden başka olmayan nurların nuru hakkı için Senden istiyorum: Nebîn "
        "Efendimiz Muhammed’in –Allah Teâlâ ona salât ve selâm etsin– yüzünü bana, Senin katında olduğu gibi göster. "
        "Âmin."]),
    123: f"Allah’ım! Senin kemâlinin sonu olmadığı gibi ve onun kemâli adedince {E} ve âline salât, selâm ve bereket eyle.",
    124: ("Allah’ım! Göklerde, yerde ve ikisinin arasında olanlar adedince ümmî Peygamber Efendimiz Muhammed’e, âline ve "
          "ashâbına salât ve selâm eyle. Ey Rabbim, gizli lütfunu işlerimizde ve bütün Müslümanların işlerinde cârî "
          "kıl. Allah’ım! Gök ve yer ehlinin salâtı gibi Efendimiz Muhammed’e salât eyle; ey Rabbim, gizli lütfunu "
          "benim işimde ve Müslümanların işlerinde cârî kıl."),
    126: ("Allah’ım! Zâtının azametinin kadrince ümmî Peygamber, Habîb, kadri yüce ve şânı büyük Efendimiz Muhammed’e "
          "salât, selâm ve bereket eyle; beni fazlınla Senden başkasına muhtaç olmaktan kurtar. Âline ve ashâbına da "
          "salât ve selâm eyle. Allah’ım! Seni zikretmem, Sana şükretmem ve Sana güzelce ibadet etmem için bana yardım "
          "et; takdirlerin cereyan ettiği şeylerde bana lütfet. Beni ve bütün Müslümanları bağışla; bana ve onlara "
          "dinde, dünyada ve âhirette geniş rahmetinle merhamet et. Ey Kerîm, ey Rahîm!"),
    127: "\n\n".join([
        "Senden başka ilâh yoktur. Muhammed’in –Allah Teâlâ ona salât ve selâm etsin– hürmetine, ey merhametlilerin "
        "en merhametlisi bize merhamet et; ey merhametlilerin en merhametlisi bizi muvaffak kıl; ey merhametlilerin "
        "en merhametlisi bizi ıslah et. “Ey ehl-i beyt! Allah’ın rahmeti ve bereketleri üzerinize olsun. Şüphesiz O, "
        "övülmeye lâyık ve şanı yücedir.” (Hûd, 73) “Ey ehl-i beyt! Allah sizden kiri gidermek ve sizi tertemiz "
        "yapmak istiyor.” (Ahzâb, 33) “Şüphesiz Allah ve melekleri Peygamber’e salât ederler. Ey iman edenler! Siz "
        "de ona salât edin ve tam bir teslimiyetle selâm verin.” (Ahzâb, 56)",
        "Allah’ım! İbrâhim’e ve İbrâhim’in âline salât ettiğin gibi Muhammed’e ve Muhammed’in âline salât eyle; "
        "şüphesiz Sen övülmeye lâyık ve şanı yücesin. İbrâhim’e ve İbrâhim’in âline âlemlerde bereket verdiğin gibi "
        "Muhammed’e ve Muhammed’in âline bereket ver; şüphesiz Sen övülmeye lâyık ve şanı yücesin. Yarattıkların "
        "adedince, nefsinin rızâsınca, Arş’ının ağırlığınca ve kelimelerinin mürekkebince; zikredenler Seni andıkça "
        "ve gâfiller Seni anmaktan gaflet ettikçe.",
        "Allah’ım! Salâvâtının en faziletlisini yarattıklarının en şereflisi Efendimiz Muhammed’e, âline ve ashâbına "
        "eyle ve selâm ver; bildiklerin adedince ve kelimelerinin mürekkebince, zikredenler Seni andıkça ve gâfiller "
        "Seni anmaktan gaflet ettikçe.",
        "Allah’ım! Kulun, Nebîn, Habîbin ve Resulün olan ümmî Peygamber Efendimiz Muhammed’e, âline ve ashâbına "
        "göklerde, yerde ve ikisinin arasında olanlar adedince salât ve selâm eyle; lütfunu işlerimizde ve bütün "
        "Müslümanların işlerinde cârî kıl, ey âlemlerin Rabbi. Allah’ım! Efendimiz Muhammed’e, âline ve ashâbına; "
        "olmuşlar, olacaklar ve Allah’ın ilminde bulunanlar adedince salât ve selâm eyle.",
        "Allah’ım! Ruhlar içinde Efendimiz Muhammed’in ruhuna, cesetler içinde cesedine, kabirler içinde –o nurdur– "
        "kabrine salât ve selâm eyle; isimler içinde ismine salât ve selâm eyle. Allah’ım! Alâmet ve bulut gölgesi "
        "sahibi, şefaat ve keramet sahibi, nübüvvet ve risâlet sahibi Efendimiz Muhammed’e salât ve selâm eyle. "
        "Allah’ım! Ebû Bekir, Ömer, Osman ve Haydar’ın (Ali’nin) iyilikleri adedince, yerin bitkileri ve ağaçların "
        "yaprakları adedince Efendimiz Muhammed’e salât ve selâm eyle.",
        "Allah’ım! Yüce makamın ve fasih dilin sahibi, güzel yüzlü Peygamber Efendimiz Muhammed’e salât ve selâm "
        "eyle. Allah’ım! Hikmet, öğüt, şefkat ve rahmetle gelen Efendimiz Muhammed’e, âline ve ashâbına salâtının ve "
        "selâmının en faziletlisiyle; bildiklerin adedince ve kelimelerinin mürekkebince salât ve selâm eyle, "
        "zikredenler onu andıkça ve gâfiller onu anmaktan gaflet ettikçe.",
        "Allah’ım! Dağınık nefisleri kendisiyle bir araya getirdiğin kulun, kalplerin karanlıklarını kendisiyle "
        "aydınlattığın Nebîn ve her sevgilinin üzerine seçtiğin Habîbin Efendimiz Muhammed’e salât ve selâm eyle. "
        "Allah’ım! Apaçık hakkı getiren, âlemlere rahmet ve insanların âlemlerin Rabbi huzurunda kalkacağı gün "
        "günahkârlara şefaatçi olarak gönderdiğin Efendimiz Muhammed’e salât ve selâm eyle.",
        "Allah’ım! Nübüvvetinin şerefine ve büyük kadrinin azametine yaraştığı şekilde Efendimiz Muhammed’e salât ve "
        "selâm eyle; onun hak ettiği kadri ve büyük mikdarınca, kerîm, (emaneti) edâ eden, emîn Resul Efendimiz "
        "Muhammed’e salât ve selâm eyle.",
        "Allah’ım! Habîb Efendimiz Muhammed’e; babası Halîl İbrâhim’e, kardeşi Kelîm Mûsâ’ya, Allah’ın ruhu emîn "
        "Îsâ’ya; kulun ve Nebîn Süleyman’a ve babası Dâvûd’a, bütün nebîlere ve resullere, göklerde ve yerlerde "
        "bulunan bütün itaat ehline salât ve selâm eyle; zikredenler Seni andıkça ve gâfiller Seni anmaktan gaflet "
        "ettikçe.",
        "Allah’ım! İnâyetin gözü, kıyametin süsü, hidayetin hazinesi, dostluk elbisesinin nakşı, memleketin gelini, "
        "hüccetin dili, ümmetin şefaatçisi, huzurun imamı ve rahmet Peygamberi Efendimiz Muhammed’e; Âdem’e, Nûh’a, "
        "Halîl İbrâhim’e, kardeşi Kelîm Mûsâ’ya, Allah’ın ruhu emîn Îsâ’ya, Dâvûd’a, Süleyman’a, Zekeriyyâ’ya, "
        "Yahyâ’ya, Şuayb’a ve onların âline salât, selâm ve bereket eyle; zikredenler Seni andıkça ve gâfiller Seni "
        "anmaktan gaflet ettikçe.",
        "Allah’ım! Ey belâda fazlı daim olan, ey ikram için ellerini açan, ey yüce ihsanların sahibi, ey günahları ve "
        "hataları bağışlayan! Huyca yaratılmışların en hayırlısı Efendimiz Muhammed’e, âline ve tertemiz, iyi "
        "ashâbına salât ve selâm eyle; bu toplulukta bizi bağışla, ey Rabbimiz. Hak olarak Allah’tan başka ilâh "
        "yoktur, Muhammed Allah’ın Resulüdür, İbrâhim Allah’ın Halîlidir; Allah Teâlâ ona salât ve selâm etsin.",
        "Ey efendim, ey Allah’ın Resulü, ey dayanağım ve ey sırtımın sığınağı, bana sen yetersin. Ey vaktin sahibi, "
        "ey zamanın gavsı, ey nebîlerin özü, ey iki âlemin cevheri; ey (dertlilere) yardıma koşan, ey fakirlerin "
        "sığınağı, sen yaratılmışların gözbebeğisin. (Her bölümün ardından “Hak olarak Allah’tan başka ilâh yoktur, "
        "Muhammed Allah’ın Resulüdür, İbrâhim Allah’ın Halîlidir” denir.)",
        "Resûlullah’ın medhini dayanağım kıldım; umulur ki o, kabre konduğumda bana yeter ve bana karşılık verir. "
        "Bana müjdeci geldiğinde ve fazlıyla affedilmiş olarak telkin edildiğimde o bana kavuşur. Ona binlerce kere "
        "bin salât ve binlerce kere bin selâm olsun. (3 defa)",
        "De ki: Allah’tan başka ilâh yoktur, Muhammed Allah’ın Resulüdür, İbrâhim Allah’ın Halîlidir; Allah Teâlâ "
        "apaçık nur, resullerin efendisi Ahmed-i Mustafâ’ya, âline ve ashâbının hepsine salât ve selâm etsin. Ey "
        "Allah, ey Rahmân, Müslümanlara merhamet et; ey Allah, ey Rahmân, Müslümanlara yardım et. Yüce sır, "
        "âlemlerin efendisi Ahmed-i Mustafâ’ya, âline ve ashâbının hepsine binlerce kere bin salât, sonra binlerce "
        "kere bin selâm olsun. Ey Hannân, ey Mennân, canımızı iman üzere al.",
        "Salâtım ve selâmım kıyamet gününe ve zamanın sonuna kadar dolunaya olsun. Allah’ın salâtları, şefaat "
        "kendisine ait olan, bulutla gölgelenmiş Peygamberimiz Muhammed’e olsun. Ey Mustafâ, Allah için! Ey "
        "Allah’ın sırrından bir sır! Ey Mustafâ, Allah için! Ey Allah’ın feyzinden bir feyz! Ey Mustafâ, Allah için! "
        "Ey Allah’ın nurundan bir nur! Ey tecelli eden, zannıma merhamet et; ey yüce olan, hâlimi düzelt. (3 defa)",
        "Ey Allah’ın Resulü, yardım ve medet! Ey Allah’ın Habîbi, dayanak sensin! Ey Allah’ın Nebîsi, hepimize "
        "şefaatçi olan sensin; Allah’a yemin olsun ki şefaati geri çevrilmeyen şefaatçisin. Allah’ım! Bize ilmi "
        "kolaylaştır. Allah’tan başka ilâh yoktur (3 defa); Muhammed hak ve sadakatle Allah’ın Resulüdür. Bütün "
        "nebî ve resullerin en şerefli nuruna salât ve selâm eyle. Hamd, âlemlerin Rabbi Allah’adır."]),
    128: "\n".join([
        "Salât ve selâm sana olsun, ey Allah’ın Habîbi!",
        "Salât ve selâm sana olsun, ey Allah’ın Resulü!",
        "Salât ve selâm sana olsun, ey öncekilerin ve sonrakilerin efendisi!",
        "Allah’ım! Efendimiz Muhammed’e ve Efendimiz Muhammed’in âline salât eyle."]),
}

YAKLASIK = {66, 68, 90, 96, 115, 117, 127}

# Çevirinin ait olduğu salavatın ilk kelimelerini doğrulamak için (id kayarsa derleme hata versin)
DOGRULA = {54: "hattâ", 63: "adede mâ halakte", 99: "da’vetit", 115: "yüsallune", 127: "La ilahe illa ente",
           128: "habib Allah", 101: "Nebîyyil Ümmiyyil", 113: "bismikel"}


def uygula(S):
    for sid, tr in CEVIRI.items():
        s = S[sid]
        assert not s["turkish"], (sid, "zaten mânâsı var")
        if sid in DOGRULA:
            assert DOGRULA[sid] in s["latin"], (sid, s["title"])
        s["turkish"] = tr
        s["issues"] = [x for x in s["issues"] if "mânâ" not in x.lower()]
        s["tamamlama"] = [NOT] + ([YAKLASIK_NOT] if sid in YAKLASIK else [])
