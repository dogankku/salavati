"""Kul İhvânî derlemesi (kaynak/derleme.txt) ile veriyi düzeltme ve genişletme.

1. Mevcut salavatlardan, mânâsı sonradan yeniden çevrilmiş olanlar derlemedeki asıl mânâyla değiştirilir.
2. Derlemede olup uygulamada olmayan salavatlar, tekrarları ayıklanarak eklenir.
Eşleştirme ve tekrar grupları tools/esle.py çıktısından elle gözden geçirilerek sabitlendi.
"""
import re
from derleme_ayristir import ayristir

# Derleme kaydı -> mevcut salavat id (aynı salavat)
MEVCUT = {8: 9, 13: 43, 23: 18, 38: 28, 39: 40, 44: 6, 47: 29, 48: 39, 51: 9, 60: 28, 61: 28, 64: 6, 65: 6,
          67: 8, 72: 28, 75: 40, 76: 11, 83: 14, 87: 2, 88: 16, 94: 8, 97: 19, 103: 16, 105: 10, 106: 11,
          108: 12, 109: 13, 111: 14, 112: 15, 113: 16, 114: 16, 115: 18, 117: 19, 118: 20, 119: 2, 120: 17,
          121: 8, 122: 26, 134: 6, 136: 28, 139: 2, 144: 16, 150: 8, 151: 9, 152: 31, 159: 24, 162: 26,
          180: 11, 191: 11, 193: 38, 194: 42, 195: 7, 196: 43, 197: 27, 198: 30, 199: 31, 200: 3,
          43: 24, 174: 24, 36: 36, 98: 36, 40: 41, 18: 10, 100: 10, 133: 10, 101: 4, 179: 1}

# Yeni salavatlar: baş kayıt -> (başlık, [aynı salavatın diğer kayıtları])
YENI = {
    1: ("Makâm-ı Mukarreb Salavatı", [50, 57, 168]),
    2: ("Mak‘ad-ı Mukarreb Salavatı", []),
    3: ("Ezvâc ve Zürriyet Salavatı", [81]),
    4: ("Cuma Salavatı", []),
    5: ("Mü’minler İçin Salavat", [9, 184]),
    6: ("Cebrâil’in Haber Verdiği Salavat", [41]),
    7: ("Kemâ Hüve Ehlühû Salavatı", []),
    10: ("Rabbe’l-Hill ve’l-Harâm Salavatı", []),
    11: ("Mahbûbe Ağacı Salavatı", [167]),
    12: ("Hattâ Lâ Yebkâ Salavatı", []),
    14: ("Hz. Ali’nin Tavsiye Ettiği Salavat", [96]),
    15: ("Cezâhü Annâ Salavatı", []),
    16: ("Hayre’l-Cezâ Salavatı", []),
    17: ("Şefâat-i Kübrâ Salavatı", []),
    19: ("Kevser Havzı Salavatı", [80]),
    20: ("İmam Şâfiî’nin Salavatı", []),
    21: ("Şiblî Hazretleri Salavatı", []),
    22: ("Hallâd bin Kesîr Salavatı", []),
    24: ("Salavât-ı Semâniye", [63]),
    25: ("Sâdeddin Hamevî Salavatı (1)", []),
    26: ("Sâdeddin Hamevî Salavatı (2)", []),
    27: ("Sâdeddin Hamevî Salavatı (3)", []),
    28: ("Sâdeddin Dımeşkî Salavatı", []),
    29: ("Şeyh Sa‘d Salavatı", []),
    30: ("Zerreler Adedince Salavat", [99]),
    31: ("Zeyneddin Güla Salavatı", []),
    32: ("Kelâmın Başında, Ortasında ve Sonunda Salavat", []),
    33: ("Salavât-ı Hızır", []),
    34: ("Hatim Salavatı", []),
    68: ("Salât-ı Melevân", [35, 89, 116, 183, 155]),
    37: ("Ağaç Yaprakları Adedince Salavat", []),
    154: ("Kemâlullah Adedince Salavat", [42, 156, 169]),
    45: ("Saadet Salavatı", [161, 175]),
    69: ("Ehl-i Muhabbet Salavatı", [46]),
    49: ("Evvelîn ve Âhirîn Salavatı (kısa)", [95]),
    124: ("Merâkı’l-İhlâs Salavatı", [52, 86]),
    62: ("Salât-ı Tefriciye (Nâriye)", [53, 73, 137, 138]),
    54: ("Kısa Salavat", [166]),
    55: ("Habîbike Salavatı", []),
    56: ("Huz Biyedî Salavatı", []),
    58: ("Cezallâhu Annâ Salavatı", []),
    66: ("Ahzâb Sûresi 56. Âyet", [132]),
    70: ("Rızâ ve Edâ Salavatı", []),
    71: ("Emîr Buhârî Salavatı", []),
    74: ("Hz. Ebû Bekir’in Salavatı", []),
    79: ("On İki Bin Salavat Değerinde Salavat", []),
    82: ("Hz. Ali’nin Okuduğu Salavat", []),
    84: ("Bütün Nebîlere Kısa Salavat", [192]),
    85: ("Abdülkâdir Geylânî Salavatı (Seyyidü’l-Kevneyn)", [142]),
    90: ("Salât-ı Münciye (geniş)", []),
    91: ("Her Vakitte Salavat", []),
    92: ("Tal‘at-i Zâtiyye Salavatı", []),
    93: ("Mâdâmeti’s-Salavât Salavatı", []),
    102: ("Peygamberimizin Eşine Öğrettiği Salavat", []),
    104: ("Ezan Duası", []),
    107: ("Hâ’u’r-Rahme Salavatı", []),
    110: ("Hasan-ı Basrî Hazretleri Salavatı", []),
    123: ("Salavât-ı Vasl", []),
    125: ("Borçtan Kurtulmak İçin Salavat", []),
    126: ("Dilek ve Hacet İçin Salavat", []),
    127: ("Gam ve Kederden Kurtulmak İçin Salavat", []),
    128: ("Belâlardan Korunmak İçin Salavat", []),
    129: ("Göz Hastalığına Karşı Dua", []),
    130: ("Rüyada Görmek İçin Salavat", []),
    131: ("Namazdaki Salavatlar (Salli – Bârik)", [185]),
    135: ("Salât-ı Ümmiye", []),
    140: ("Salât-ı Câmia", []),
    141: ("Dört Büyük Halifenin Salavatı", []),
    143: ("Salavât-ı A‘zam", []),
    145: ("Salavât-ı Cevheretü’l-Kemâl", []),
    146: ("Salavât-ı Yâkûtiyye — İmam Şâzelî", []),
    147: ("Salavât-ı Mechûle", []),
    149: ("Salavât-ı Künhiyye", []),
    153: ("Ente Lehâ Ehlün Salavatı", []),
    157: ("Efdal-i İbâd Salavatı", []),
    160: ("Nefesler Adedince Salavat", []),
    170: ("İbrâhimiyye Salavatı", []),
    171: ("İn‘âm Salavatı", [148]),
    172: ("Kemâliye Salavatı", []),
    173: ("Lütf-u Hafî Salavatı", []),
    176: ("A‘lâ Salavatı", []),
    177: ("A‘le’l-Kadr Salavatı", []),
    178: ("Salavât-ı Rufâiyye", []),
    181: ("Yâ Habîballah Salavatı", []),
    182: ("İlmin Adedince Salavat", []),
    186: ("Elfü Elf Salât", [189]),
    190: ("Dört Melek Salavatı", []),
}
# Bilinçli olarak alınmayanlar: 77, 78 (hadis, salavat metni yok), 163–165 (kısa kalıp ifadeler),
# 187 (Risale-i Nur'dan Türkçe metin), 188 (derleyicinin kendi Türkçe duası), 158 (diğer kayıtların birleşimi).

KAYNAK_NOTU = "Mânâ derlemedeki asıl mânâdır."


def not_temizle(on, baslik):
    s = re.sub(r"\bAçıklama Yok\b|\bYOK\b", "", on)
    s = re.sub(r"^34\s+", "", s.strip())
    # başta tekrarlanan başlık/büyük harfli başlıklar
    parcalar = [p for p in re.split(r"\s{2,}|\n", s) if p.strip()]
    s = " ".join(parcalar)
    bas, son = s[:90], s[90:]
    bas = re.sub(r"\b([A-ZÇĞİÖŞÜÂÎÛ’'\-\.\(\) ]{8,})\b", lambda m: "" if m.group(1).upper() == m.group(1) and len(m.group(1).split()) > 1 else m.group(1), bas)
    s = bas + son
    s = re.sub(r"\s+", " ", s).strip(' ":;')
    # baştaki kısa başlık tekrarını at
    for _ in range(2):
        m = re.match(r"^(.{3,120}?)\s+\1\b\s*", s, re.I)
        if m:
            s = s[m.end():]
    s = re.sub(r"^Peygamber efendimiz \(s\.a\.v\) buyurmuş(tur)?\s+(?=Peygamber efendimiz buyurmuş|\")", "", s)
    s = s.replace("Peygamber efendimiz buyurmuş:", "Peygamber Efendimiz buyurmuştur:")
    # ilk tırnaktan önceki kısa başlık parçasını at
    k = s.find('"')
    if 0 < k <= 60 and not re.search(r"rivayet|buyur|kitab|nakl|tavsiye", s[:k], re.I):
        s = s[k + 1:]
    s = re.sub(r"^\s*(Fazilet(i)?|Sırları|fazileti|Fazilet Sırları)\s*:?\s*", "", s).strip()
    if s.count('"') % 2:
        s = s.replace('"', "")
    s = s.strip(' "')
    if len(s) < 60 and not re.search(r"\d", s) and not s.endswith("."):
        return ""
    if len(s) < 25:
        return ""
    return s


def latin_temizle(s):
    s = s.replace("*", "\n").replace(" Resim ", " ")
    s = re.sub(r"\n\s*\n+", "\n", s)
    s = re.sub(r",\s*\n", ",\n", s)
    return "\n".join(x.strip().strip('"').strip() for x in s.split("\n") if x.strip()).strip()


def mana_temizle(s):
    s = re.sub(r"^\s*[.\s]+", "", s)
    s = s.replace("Mükerrer=", "").replace("Teâlâ nın", "Teâlâ’nın")
    return s.strip().strip('"“”').strip()


def uygula(S, kaynak_yolu):
    K = {r["no"]: r for r in ayristir(open(kaynak_yolu, encoding="utf-8").read())}

    def mana(no):
        return mana_temizle(K[no]["mana"])

    # --- 1. Mevcut salavatlar: kendi çevirilerimi derlemedeki asıl mânâlarla değiştir ---
    for sid, no in [(2, 87), (3, 200), (31, 199), (30, 198), (38, 193), (39, 48), (12, 108), (17, 120), (8, 150)]:
        S[sid]["turkish"] = mana(no)
        S[sid]["tamamlama"] = []
    S[8]["note"] = (S[8]["note"] + " Peygamber Efendimiz bu salavatı Hz. Âişe validemize emir buyurmuştur.").strip()
    S[8]["tamamlama"] = ["Kaynakta bu okunuşun yanında Hz. Ali’nin salavatının mânâsı yer alıyordu; o salavat ayrı olarak eklendi."]
    S[39]["note"] = ("Rüyada Hz. Fâtıma’yı gören bir zat bu salavatın ona ait olup olmadığını sormuş; Hz. Fâtıma “evet” "
                     "demiş ve bir defa okunsa sevabını yazmaya denizlerin mürekkep, ağaçların kalem olsa yetmeyeceğini "
                     "söylemiştir. (İlahi Emirler, H. Arif Pamuk, s. 118)")
    # Fethiyye ve Teslimât: derlemedeki tam metin
    S[40]["latin"] = latin_temizle(K[75]["latin"])
    S[40]["turkish"] = re.sub(r"\n\s*\n", "\n", mana(75).split("Teveccüh :")[0]).strip()
    S[40]["note"] = (S[40]["note"] + " Seyyid Ali Hemedânî Hazretleri: 40 sabah farz namazından sonra okuyanın bağlanmış "
                     "işleri açılır. Bir kısmını Evrâd-ı Fethiyye’nin sonunda kaydetmiştir.").strip()
    S[40]["tamamlama"] = []
    S[41]["latin"] = latin_temizle(K[40]["latin"])
    S[41]["turkish"] = re.sub(r"\n\s*\n+", "\n", mana(40)).strip()
    S[41]["note"] = (S[41]["note"] + " Rivayete göre 7 gün 7 gece her namazdan sonra 11 salavat getirip bu salavatı 7 kere "
                     "okuyanın isteği kabul olunur.").strip()
    S[41]["tamamlama"] = []
    # 14: başlık hatası (Hasan-ı Basrî'nin salavatı ayrı bir metindir)
    S[14]["title"] = "Muhammed Şemseddin el-Hanefî Salavatı (2)"
    hasan_notu = S[14]["note"]
    S[14]["note"] = ""
    S[9]["note"] = ("Hadis hâfızı Celâleddin Suyûtî, Rasûlullah’ın “Her kim bu salâvât-ı şerîfeyi devamlı okursa "
                    "rüyasında beni görür” buyurduğunu bildirmiştir.")
    S[9]["tamamlama"] = ["Arapça metin sonradan eklendi; okunuş ve mânâ derlemeyle uyumludur."]
    S[11]["tamamlama"] = ["Arapça metin sonradan eklendi; okunuş derlemeyle doğrulandı."]
    S[16]["tamamlama"] = ["Arapça metin sonradan eklendi; okunuş derlemeyle doğrulandı."]
    S[43]["tamamlama"] = ["Arapça metin sonradan eklendi; okunuş ve mânâ derlemede de yer alır."]

    # --- 2. Yeni salavatlar ---
    yeni_id = max(S) + 1
    eklenen = []
    for bas, (baslik, digerleri) in YENI.items():
        uyeler = [bas] + digerleri
        r = K[bas]
        latin = latin_temizle(r["latin"])
        tr_no = next((n for n in uyeler if K[n]["mana"]), None)
        tr = mana(tr_no) if tr_no else ""
        cev = K[tr_no]["cevirmen"] if tr_no else ""
        not_ = next((x for x in (not_temizle(K[n]["on"], baslik) for n in uyeler) if x), "")
        S[yeni_id] = {"id": yeni_id, "title": baslik, "arabic": "", "latin": latin, "turkish": tr,
                      "note": not_, "issues": [], "tamamlama": [], "kaynak_no": uyeler,
                      "cevirmen": cev}
        eklenen.append(yeni_id)
        yeni_id += 1
    bul = {S[i]["kaynak_no"][0]: i for i in eklenen}

    # Elle düzeltmeler
    i = bul[12]
    S[i]["latin"], _, ek = S[i]["latin"].partition("NOT:")
    S[i]["latin"] = S[i]["latin"].strip()
    S[i]["note"] = (S[i]["note"] + " Not: Ravzatü’l-Ulemâ bu salavatın sonuna “Ve sellim alennebiyyi seyyidinâ "
                    "Muhammedin hattâ lâ yebkâ min selâmike şey’ün” cümlesini ekler.").strip()
    i = bul[107]
    tr106 = mana(106)
    S[i]["turkish"] = tr106.split("Not:")[0].replace("Başka Kaynakta", "").strip()
    S[i]["note"] = "Evliyâullahın ehemmiyetle okudukları bir salâvâttır."
    S[bul[110]]["note"] = hasan_notu
    S[bul[131]]["note"] = "İkinci kısımda “salli” (salât eyle) yerine “bârik” (mübarek eyle) geçer."
    S[bul[124]]["note"] = "40 gün sabah namazından sonra okuyanın istediği hayırlı bir iş gerçekleşir."
    S[bul[178]]["note"] = "Ahmed er-Rufâî Hazretlerinin okuduğu salavat."
    S[bul[45]]["note"] = "700 bin salavat kuvvetinde olduğu rivayet edilir."
    S[bul[160]]["note"] = "600 bin salavat değerinde olduğu rivayet edilir."
    i = bul[177]
    S[i]["latin"] = S[i]["latin"].split("\nAllahümme Salli Mumammedin")[0].strip()
    i = bul[85]
    S[i]["turkish"] = re.sub(r"\)\s*$", "", S[i]["turkish"])
    i = bul[62]
    S[i]["turkish"] = S[i]["turkish"].split("Başka Çeviri")[0].strip().strip("“”\"").strip()
    i = bul[44] if 44 in bul else None
    for i in eklenen:
        if S[i]["cevirmen"]:
            S[i]["note"] = (S[i]["note"] + f" Mânâ çevirisi: {S[i]['cevirmen']}.").strip()
        S[i].pop("cevirmen")
    return eklenen
