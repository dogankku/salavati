"""Kaynakta eksik kalan kısımların tamamlanması (Aralık 2026).

Türkçe mânâ eklemeleri, veride zaten bulunan Latin okunuştan yeni yapılmış çevirilerdir.
Eklenen Arapça metinler ve okunuşlar, salavat mecmualarında yaygın olan klasik metinlerdir
(Kadı İyâz, eş-Şifâ; Ahmed el-Bedevî ve Nûri'l-Kıyâme salavatlarının bilinen metinleri).
Her ekleme ilgili salavatın `tamamlama` alanında açıklanır ve uygulamada görünür.
"""

CEVIRI = "Türkçe mânânın eksik kısmı, Latin okunuştan yeniden çevrilerek tamamlandı."
CEVIRI_TAM = "Türkçe mânâ kaynakta yoktu; Latin okunuştan yeniden çevrildi."
METIN = "Arapça metin ve okunuş, salavat mecmualarındaki yaygın metinden eklendi."


def uygula(S):
    def ekle(i, eski_son, yeni_son, alan="turkish"):
        v = S[i][alan]
        assert v.endswith(eski_son), (i, v[-40:])
        S[i][alan] = v[: len(v) - len(eski_son)] + yeni_son

    def bitti(i, *notlar):
        S[i]["issues"] = []
        S[i]["tamamlama"] = list(notlar)

    # 1 — İbn Abbas kısmının mânâsı
    ekle(1, "Seyyidimiz,", "Seyyidimiz ve Mevlâmız Muhammed’e salât eyle! Ey yücelikler sahibi, bu akşam vaktinde bizi bağışla!")
    bitti(1, CEVIRI)
    # 2 — Dessûkî
    ekle(2, "Bana her", "Bana gizli olan her sırrı aç, ey Hayy ve Kayyûm!")
    bitti(2, CEVIRI)
    # 3 — Nablûsî
    ekle(3, "o nimet yurduna ve", "o nimet yurduna ve Kerîm Zâtının cemâlini görmeye ulaştıran bir vesile kıl! Ey Azîm olan, ey Allah!\"")
    bitti(3, CEVIRI)

    # 8 — Latin okunuş bütün peygamberlere salavat; mânâ ise Hz. Ali'nin salavatına ait.
    ali_mana = S[8]["turkish"]
    S[8]["title"] = "Bütün Peygamberlere Salavat"
    S[8]["turkish"] = ("Allah’ım! Efendimiz Muhammed’e; Âdem’e, Nûh’a, İbrâhim’e, Mûsâ’ya, Îsâ’ya ve bunların "
                       "arasında gelen bütün nebî ve resullere salât ve selâm eyle. Allah Teâlâ’nın salâtı ve "
                       "selâmı hepsinin üzerine olsun.")
    bitti(8, CEVIRI_TAM, "Kaynakta bu okunuşun yanında Hz. Ali’nin salavatının mânâsı yer alıyordu; o salavat ayrı olarak eklendi.")
    S[43] = {"id": 43, "title": "İmâm-ı Alî Hazretleri Salavatı",
             "arabic": "لَبَّيْكَ اللّٰهُمَّ رَبِّي وَسَعْدَيْكَ، صَلَوَاتُ اللّٰهِ الْبَرِّ الرَّحِيمِ وَالْمَلَائِكَةِ الْمُقَرَّبِينَ وَالنَّبِيِّينَ وَالصِّدِّيقِينَ وَالشُّهَدَاءِ وَالصَّالِحِينَ وَمَا سَبَّحَ لَكَ مِنْ شَيْءٍ يَا رَبَّ الْعَالَمِينَ، عَلَى مُحَمَّدِ بْنِ عَبْدِ اللّٰهِ خَاتَمِ النَّبِيِّينَ وَسَيِّدِ الْمُرْسَلِينَ وَإِمَامِ الْمُتَّقِينَ وَرَسُولِ رَبِّ الْعَالَمِينَ، الشَّاهِدِ الْبَشِيرِ الدَّاعِي إِلَيْكَ بِإِذْنِكَ السِّرَاجِ الْمُنِيرِ، وَعَلَيْهِ السَّلَامُ",
             "latin": "Lebbeyk Allâhumme Rabbî ve sa‘deyk. Salavâtullâhi’l-berri’r-rahîm ve’l-melâiketi’l-mukarrabîn ve’n-nebiyyîne ve’s-sıddîkîne ve’ş-şühedâi ve’s-sâlihîn ve mâ sebbeha leke min şey’in yâ Rabbe’l-âlemîn, alâ Muhammedi’bni Abdillâh, hâtemi’n-nebiyyîn ve seyyidi’l-mürselîn ve imâmi’l-müttekîn ve Rasûli Rabbi’l-âlemîn, eş-şâhidi’l-beşîri’d-dâî ileyke bi-iznike’s-sirâci’l-münîr, ve aleyhi’s-selâm.",
             "turkish": ali_mana,
             "note": "Kadı İyâz’ın eş-Şifâ’sında Hz. Ali’den rivayet edilir; Hz. Ali bu salavattan önce Ahzâb sûresinin 56. âyetini okurdu.",
             "issues": [], "tamamlama": [METIN]}

    # 9 — başlık ve mânâ "ruhlar içinde" salavatına ait; okunuş başka bir salavatın
    evvelin_latin = S[9]["latin"]
    S[9]["arabic"] = "\n".join([
        "اللّٰهُمَّ صَلِّ عَلَى رُوحِ سَيِّدِنَا مُحَمَّدٍ فِي الْأَرْوَاحِ",
        "اللّٰهُمَّ صَلِّ عَلَى جَسَدِ سَيِّدِنَا مُحَمَّدٍ فِي الْأَجْسَادِ",
        "اللّٰهُمَّ صَلِّ عَلَى قَبْرِ سَيِّدِنَا مُحَمَّدٍ فِي الْقُبُورِ"])
    S[9]["latin"] = "\n".join([
        "Allâhümme salli alâ rûhi seyyidinâ Muhammedin fi’l-ervâh.",
        "Allâhümme salli alâ cesedi seyyidinâ Muhammedin fi’l-ecsâd.",
        "Allâhümme salli alâ kabri seyyidinâ Muhammedin fi’l-kubûr."])
    bitti(9, METIN, "Kaynakta bu mânânın yanında başka bir salavatın okunuşu yer alıyordu; o salavat ayrı olarak eklendi.")
    S[44] = {"id": 44, "title": "Evvelîn ve Âhirîn Salavatı", "arabic": "",
             "latin": evvelin_latin.replace(" Ve salli", "\nVe salli"),
             "turkish": ("Allah’ım! Öncekiler arasında Efendimiz Muhammed’e salât ve selâm eyle. Sonrakiler arasında "
                         "Efendimiz ve Mevlâmız Muhammed’e salât ve selâm eyle. Nebîler arasında Efendimiz Muhammed’e "
                         "salât ve selâm eyle. Resuller arasında Efendimiz Muhammed’e salât ve selâm eyle. Din gününe "
                         "kadar mele-i a‘lâda (en yüce topluluk içinde) Efendimiz Muhammed’e salât ve selâm eyle; her "
                         "vakitte ve her anda."),
             "note": "", "issues": [], "tamamlama": [CEVIRI_TAM]}

    # 11 — Salât-ı Nûri'l-Kıyâme okunuşu
    S[11]["arabic"] = ("اللّٰهُمَّ صَلِّ وَسَلِّمْ عَلَى سَيِّدِنَا وَمَوْلَانَا مُحَمَّدٍ بَحْرِ أَنْوَارِكَ وَمَعْدِنِ أَسْرَارِكَ وَلِسَانِ حُجَّتِكَ "
                       "وَعَرُوسِ مَمْلَكَتِكَ وَإِمَامِ حَضْرَتِكَ وَطِرَازِ مُلْكِكَ وَخَزَائِنِ رَحْمَتِكَ وَطَرِيقِ شَرِيعَتِكَ الْمُتَلَذِّذِ بِتَوْحِيدِكَ، "
                       "إِنْسَانِ عَيْنِ الْوُجُودِ وَالسَّبَبِ فِي كُلِّ مَوْجُودٍ، عَيْنِ أَعْيَانِ خَلْقِكَ الْمُتَقَدِّمِ مِنْ نُورِ ضِيَائِكَ، صَلَاةً تَدُومُ "
                       "بِدَوَامِكَ وَتَبْقَى بِبَقَائِكَ، لَا مُنْتَهَى لَهَا دُونَ عِلْمِكَ، صَلَاةً تُرْضِيكَ وَتُرْضِيهِ وَتَرْضَى بِهَا عَنَّا يَا رَبَّ الْعَالَمِينَ")
    S[11]["latin"] = ("Allâhümme salli ve sellim alâ seyyidinâ ve mevlânâ Muhammedin bahri envârike ve ma‘deni esrârike ve "
                      "lisâni hüccetike ve arûsi memleketike ve imâmi hadratike ve tırâzi mülkike ve hazâini rahmetike ve "
                      "tarîki şerîatike’l-mütelezzizi bi-tevhîdike, insâni ayni’l-vücûd ve’s-sebebi fî külli mevcûd, ayni "
                      "a‘yâni halkıke’l-mütekaddimi min nûri ziyâike, salâten tedûmu bi-devâmike ve tebkâ bi-bekâike, lâ "
                      "müntehâ lehâ dûne ilmike, salâten turdîke ve turdîhi ve tardâ bihâ annâ yâ Rabbe’l-âlemîn.")
    bitti(11, METIN)

    # 12
    S[12]["turkish"] = ("Allah’ım! Kalbini celâlinle, gözünü cemâlinle doldurduğun, böylece sevinçli, mesrur, desteklenmiş ve "
                        "yardım görmüş hâle gelen Efendimiz ve Mevlâmız Muhammed’e, âline ve ashâbına salât ve selâm eyle; "
                        "pek çok selâmla selâmla. Bunun için hamd Allah’adır.")
    bitti(12, CEVIRI_TAM)

    # 14 — Hasan-ı Basrî
    ekle(14, "fazlı ve", "fazlın ve sayısınca en temiz tahiyyelerini; insanlık âleminin en şereflisine, îmânî hakikatlerin "
         "toplandığı yere, ihsânî tecellilerin Tûr’una, rahmânî sırların iniş yerine, nebîler gerdanlığının ortadaki "
         "incisine, resuller ordusunun öncüsüne, ikram edilmiş peygamberler kafilesinin önderine, bütün yaratılmışların "
         "en faziletlisine; en yüce izzet sancağını taşıyana, en parlak şerefin dizginlerine sahip olana; ezelî sırların "
         "şahidine, ilk ve önceki nurların müşâhidine; kıdem lisanının tercümanına, ilmin, hilmin ve hikmetin kaynağına; "
         "cüz’î ve küllî cömertlik sırrının mazharına, yüce ve aşağı varlık gözünün bebeğine; iki âlemin bedenindeki ruha, "
         "iki yurdun hayat pınarına; kulluğun en yüce derecesini gerçekleştirene, seçkinlik makamlarının ahlâkıyla "
         "ahlâklanana; en büyük Halîl’e, en kerîm Habîb’e, Abdülmuttalib oğlu Abdullah oğlu Efendimiz Muhammed’e kıl! "
         "Bütün nebîlere ve resullere, onların âline ve ashâbının hepsine de; zâkirler Seni andıkça, gâfiller onları "
         "anmaktan gaflet ettikçe. Ve pek çok selâmla selâm eyle!")
    bitti(14, CEVIRI)

    # 16 — Bedevî: okunuşun sonu ve Arapçası
    ekle(16, "Ver", "Ver-rütbetil aliyyeti, men indereceti’n-nebiyyûne tahte livâihî fehüm minhü ve ileyh. Ve salli ve "
         "sellim ve bârik aleyhi ve alâ âlihî ve sahbihî adede mâ halakte ve razakte ve emette ve ahyeyte ilâ yevmi "
         "teb‘asü men efneyte, ve sellim teslîmen kesîrâ, ve’l-hamdü lillâhi Rabbi’l-âlemîn.", alan="latin")
    S[16]["arabic"] = ("اللّٰهُمَّ صَلِّ وَسَلِّمْ وَبَارِكْ عَلَى سَيِّدِنَا وَمَوْلَانَا مُحَمَّدٍ شَجَرَةِ الْأَصْلِ النُّورَانِيَّةِ وَلَمْعَةِ الْقَبْضَةِ "
                       "الرَّحْمَانِيَّةِ وَأَفْضَلِ الْخَلِيقَةِ الْإِنْسَانِيَّةِ وَأَشْرَفِ الصُّوَرِ الْجِسْمَانِيَّةِ وَمَعْدِنِ الْأَسْرَارِ الرَّبَّانِيَّةِ "
                       "وَخَزَائِنِ الْعُلُومِ الْاِصْطِفَائِيَّةِ، صَاحِبِ الْقَبْضَةِ الْأَصْلِيَّةِ وَالْبَهْجَةِ السَّنِيَّةِ وَالرُّتْبَةِ الْعَلِيَّةِ، مَنِ "
                       "انْدَرَجَتِ النَّبِيُّونَ تَحْتَ لِوَائِهِ فَهُمْ مِنْهُ وَإِلَيْهِ، وَصَلِّ وَسَلِّمْ وَبَارِكْ عَلَيْهِ وَعَلَى آلِهِ وَصَحْبِهِ عَدَدَ "
                       "مَا خَلَقْتَ وَرَزَقْتَ وَأَمَتَّ وَأَحْيَيْتَ إِلَى يَوْمِ تَبْعَثُ مَنْ أَفْنَيْتَ، وَسَلِّمْ تَسْلِيمًا كَثِيرًا، وَالْحَمْدُ لِلّٰهِ رَبِّ الْعَالَمِينَ")
    bitti(16, METIN)

    # 17
    S[17]["turkish"] = ("Allah’ım! Nurların nuru, sırların sırrı, ağyârın (Allah’tan başkasına bağlanmanın) panzehiri, kolaylık "
                        "kapısının anahtarı olan seçilmiş Efendimiz Muhammed’e, tertemiz âline ve hayırlı ashâbına, Allah’ın "
                        "nimetleri ve ikramları adedince salât, selâm ve bereket eyle!")
    bitti(17, CEVIRI_TAM)

    # 25 — Gâyâtü'l-Hayrât
    S[25]["turkish"] = "\n".join([
        "1) Allah’ım! Varlık zerrelerinin ağırlıkları adedince, devamlı olarak; ve ey her şeyi bilen, ilminin kuşattığı, "
        "olmuş ve ebedler boyu olacak her şey adedince Efendimiz Muhammed’e, âline, ashâbına ve bütün nebîlere –onlara "
        "selâm olsun– salât eyle.",
        "2) Rabbim! Varlık zerrelerinin kendi içlerinde birbiriyle çarpımından tam olarak hâsıl olan ağırlıklar adedince, "
        "devamlı olarak, ve bunun bin kere bin binlerce katı kadar –ey Kerîm– seçkin Resûlün, insanların efendisi "
        "Muhammed’e salât eyle.",
        "3) Rabbim! Kâinatta ve mekânın ötesinde, haşirden ve kıyam gününden sonrasına kadar yokluktan var etmeye gücün "
        "yettiği şeylerin ağırlıkları adedince, ve bunların kendi içlerinde çarpımından dâimâ hâsıl olan adedince –ey "
        "Alîm– bütün yaratılmışlardan seçtiğin ve en yüce makama yükselttiğin zâta salât eyle.",
        "4) Rabbim! Emirler, yasaklar, âyetler ve hükümler adedince; kalplere düşen düşünceler, vesveseler ve ilhamlar "
        "adedince; mahlûkatın hareketleri, durgunlukları, nefesleri ve renkleri adedince; üstün kıldığın, kendine "
        "yaklaştırdığın ve üzerine sözlerin en güzelini indirdiğin zâta salât eyle.",
        "5) Rabbim! Ruh ve cisim türlerinin tek tek fertleri adedince; bu yurtta ve selâmet yurdunda yaratıp var ettiğin "
        "her şey adedince; iki âlemin varlıkları ve içlerindeki hakikat ve incelikler adedince; o olmasaydı mahlûkatı ve "
        "büyük felekleri yaratmayacağın zâta salât eyle.",
        "6) Rabbim! Yerin altından Arş’ın en yükseğine kadar imkân dairesindeki zerrelerin ve cennetlerde olacak şeylerin "
        "ağırlıkları adedince, ve bunların kendi sayılarıyla çarpımından hâsıl olan adedince –ey Muhît– seçilmiş Habîbin, "
        "âhir zaman Nebîsi Muhammed’e salât eyle."])
    bitti(25, CEVIRI_TAM, "Okunuşta her kıta kaynakta iki kez yazılmıştır; mânâ her kıtayı bir kez verir.")

    # 40 — Salâvât-ı Fethiyye
    hitap = ["Allah’ın Resûlü", "Allah’ın Habîbi", "Allah’ın Halîli (dostu)", "Allah’ın seçkini", "Allah’ın sırdaşı",
             "Allah’ın yarattıklarının en hayırlısı", "Allah’ın seçtiği", "Allah’ın süslediği", "Allah’ın gönderdiği",
             "Allah’ın şereflendirdiği", "Allah’ın yücelttiği", "Allah’ın ikram ettiği", "resullerin efendisi",
             "takva sahiplerinin imamı", "nebîlerin sonuncusu", "günahkârların şefaatçisi", "âlemlerin Rabbinin Resûlü",
             "öncekilerin efendisi", "sonrakilerin efendisi", "resullerin önderi", "ümmetin şefaatçisi", "himmeti yüce olan",
             "hamd sancağını taşıyan", "Makâm-ı Mahmûd’un sahibi", "varılacak Havz’ın sâkîsi",
             "kıyamet günü insanların en çoğunun ardından gideceği", "Âdemoğlunun efendisi",
             "öncekilerin ve sonrakilerin en kerîmi", "müjdeci", "uyarıcı",
             "Allah’ın izniyle O’na çağıran ve nur saçan kandil"]
    assert len(hitap) == len(S[40]["latin"].split("\n")), "Fethiyye satır sayısı"
    S[40]["turkish"] = "\n".join(f"Salât ve selâm sana olsun, ey {h}!" for h in hitap)
    bitti(40, CEVIRI_TAM)

    # 30 — Geylânî Kübrâ
    ekle(30, "ve mukarreb", "ve ikrâma mazhar nebîlerin hakka’l-yakînince bilinendir. O zât ki resullerden azim sahipleri "
         "onun celâl nurları karşısında kendinden geçti; Allah’a en yakın büyük melekler onun hakikatlerini kavramakta "
         "hayrete düştü. Yüce Kur’an’da apaçık Arapça bir dille onun hakkında şu indirildi: “Andolsun ki Allah, "
         "mü’minlere kendi içlerinden, onlara âyetlerini okuyan, onları arındıran, onlara Kitab’ı ve hikmeti öğreten bir "
         "Resul göndermekle büyük bir lütufta bulunmuştur. Hâlbuki onlar daha önce apaçık bir sapıklık içindeydiler.” "
         "(Âl-i İmrân, 164)")
    bitti(30, CEVIRI)

    # 31
    ekle(31, "sınırı (gayesi) ve sonu", "sınırı (gayesi), sonu ve kesilmesi olmayan; Senin devâmınca dâim olan bir salât! "
         "Onun âline ve ashâbına da salât eyle ve bunun gibi pek çok selâmla selâm eyle!")
    bitti(31, CEVIRI)

    # 35
    S[35]["turkish"] = (
        "Salât ve selâm sana olsun ey Allah’ın Resûlü, ey Allah’ın Habîbi, ey Allah’ın Nebîsi; ey Hâşimî, Kureyşî, Mekkî "
        "ve Medenî olan; ey Mustafâ (seçilmiş), Müctebâ (beğenilmiş), Müzekkâ (arındırılmış), Muallâ (yüceltilmiş); ey "
        "Muhammed, ey Ahmed; ey ümmetin şefaatçisi, ey nebîlerin sonuncusu, ey öncekilerin ve sonrakilerin efendisi; ey "
        "tâc, Kevser ve nizâm sahibi; ey ümmî Arap Peygamber; ey resullerin ve nebîlerin sonuncusu; ey âlemlere rahmet; "
        "ey yolunu şaşırmışları doğru yola ileten; ey günahkârların şefaatçisi!\n\n"
        "Allah’ım! Mü’minlerin, resullerin ve âlemlerin; ibadet edenlerin, kıyamda, rükûda ve secdede bulunanların; "
        "zâhidlerin, sabredenlerin, şükredenlerin, zikredenlerin, temiz olanların, sâliklerin, doğruların, hâfızların, "
        "hamd edenlerin, yardım edenlerin, faziletlilerin, şefaatçilerin, huşû sahiplerinin, öğüt verenlerin, "
        "cömertlerin, vârislerin; öncekilerin ve sonrakilerin; en kerîmlerin ve en nurluların; mücâhidlerin, sınır "
        "bekçilerinin, takva sahiplerinin, ikram görenlerin, doğru yolu gösterenlerin, şefkat edenlerin, ihsan "
        "edenlerin, sadaka verenlerin, arınanların, övülenlerin, bütün yaratılmışların ve rızıklandırılanların efendisi "
        "Muhammed’e salât eyle!")
    bitti(35, CEVIRI_TAM, "Mânâ isimlerin topluca çevirisidir; okunuştaki birkaç kelime kaynakta bozuk yazıldığı için çevrilmemiştir.")

    # 41 — Salâvât-ı Teslimât
    S[41]["turkish"] = "\n".join([
        "Selâm sana, ey iki Harem’in (Mekke ve Medine’nin) imamı!",
        "Selâm sana, ey doğu ile batının (iki ufkun) imamı!",
        "Selâm sana, ey insanlara ve cinlere gönderilen Resul!",
        "Selâm sana, ey iki âlemdekilerin ve iki yurttakilerin şefaatçisi!",
        "Selâm sana, ey iki kıblenin sahibi!",
        "Selâm sana, ey iki doğunun nuru ve iki batının ışığı!"])
    bitti(41, CEVIRI_TAM)

    # 38
    satir = "Efendimiz Muhammed’e ve Efendimiz Muhammed’in âilesine salât ve selâm et!"
    S[38]["turkish"] += " " + " ".join([
        f"Allah’ım! Kuşluk vaktinin güneşi {satir}", f"Allah’ım! Hidayetin nuru {satir}",
        f"Allah’ım! Kulun {satir}", f"Allah’ım! Nebîmiz {satir}", f"Allah’ım! Resulümüz ve en kerîmimiz {satir}",
        f"Allah’ım! Şefaatçimiz ve günahlarımızın şefaatçisi {satir}",
        "Allah’ın ilmindekiler adedince, Allah’ın mülkü devam ettikçe dâim olan bir salâtla; onun âline, ashâbına ve "
        "bütün ümmetine de. Salât ve selâm, öncekilerin ve sonrakilerin efendisi Efendimiz Muhammed’e olsun; Rahmân’ın "
        "salâvâtı onun üzerine olsun. Hamd, âlemlerin Rabbi Allah’adır."])
    bitti(38, CEVIRI)

    # 39
    S[39]["turkish"] += " Allah’ım! Cennet ehlinin ve Allah’ın mü’min kullarının imamı olan O yüce Zât’a (sav) salât ü selâm et!"
    bitti(39, CEVIRI)
