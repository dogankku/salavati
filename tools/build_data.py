"""Ham PDF aktarımı salavats_full.json -> temizlenmiş veri.
Her düzeltme açıkça tanımlı; bulunamayan metin hata verir."""
import json, re, sys

SRC, OUT_JSON, OUT_JS = sys.argv[1], sys.argv[2], sys.argv[3]
raw = json.load(open(SRC, encoding="utf-8"))
S = {s["id"]: {"id": s["id"], "title": s["title"], "arabic": "", "latin": s["arabic_latin"].strip(),
               "turkish": s["turkish"].strip(), "note": "", "issues": []} for s in raw}

def cut_tail(i, tail, field="turkish"):
    """Metnin sonundaki parçayı keser ve döndürür."""
    t = S[i][field]
    k = t.rfind(tail)
    assert k >= 0 and t[k:].strip() == tail.strip(), (i, tail[:40])
    S[i][field] = t[:k].rstrip()
    return tail.strip()

def latin_spill(i, marker="MÂNÂSI:"):
    """Türkçe alanın başına taşmış Latin okunuşu geri taşır."""
    t = S[i]["turkish"]
    k = t.index(marker)
    S[i]["latin"] = (S[i]["latin"] + " " + t[:k].strip()).strip()
    S[i]["turkish"] = t[k + len(marker):].strip()

def issue(i, msg):
    S[i]["issues"].append(msg)

# --- Sonraki salavatın başlığı/girişi öncekinin sonuna yapışmış: kes ---
for i, tail in [(4, "Nureddin Şevnî"), (5, "Muhammed Şemseddin ibni Ebi'l-Hasani'l- Bekri"),
                (7, "İmâm-ı Alî (keremullahi veche)’ye ait salâvâtı şerîfe:"), (11, "Nureddin Şevnî"),
                (15, "Seyyid Ahmed el Bedevî"), (17, "Seyyid Ahmed el Bedevî"),
                (18, "Sultan Muhammedi’l-Gazzevî"), (19, "Ahmed bin İdris"), (22, "Ahmedî İdrisî")]:
    cut_tail(i, tail)

t9 = cut_tail(9, "Ebu Bekir (radiyallahu anhu)’nun rivâyet ettiği Rasûlullah (sallallahu aleyhi ve sellem)’in buyurduğu salâvât:")
cut_tail(10, "Salâtı Nuri’l-Kıyâmeti salâvâtı: Evliyâullah’ın önem verdiği bir salâvât.")
S[11]["note"] = "Evliyâullah’ın önem verdiği bir salâvât."

# #8: fazilet notu bu salavatın (tüm peygamberler) Latin metnine ait
S[8]["note"] = cut_tail(8, "Bu salâvât-ı şerîfeyi uykuya yatacağı zaman okuyan kimseye cümle peygamberlerin ona şefâatçı olacağına dair hadis-i şerîfe vardır ve önemli bir salâvât olup 3 defa okunması tavsiye edilmiştir.")
issue(8, "Türkçe mânâ, Latin okunuştaki salavata değil İmâm-ı Alî’nin başka bir salavatına ait görünüyor; İmâm-ı Alî salavatının okunuşu kaynakta yok.")
issue(9, "Latin okunuş (“fi’l-evvelîn…”) ile Türkçe mânâ (“ruhlar içinde…”) farklı salavatlara ait.")

S[12]["note"] = cut_tail(12, "Feyzi ve bereketi bol bir salâvâttır.")
# #11'in Latin okunuşu #5'in aynısı, #12'nin mânâsı #5'in aynısı -> kaldır
assert S[11]["latin"] == S[5]["latin"]; S[11]["latin"] = ""
issue(11, "Salât-ı Nûri’l-Kıyâmet’in okunuşu kaynakta yanlışlıkla 5. salavatın okunuşuyla değiştirilmiş; okunuş eksik.")
assert S[12]["turkish"].startswith(S[5]["turkish"][:200]); S[12]["turkish"] = ""
issue(12, "Mânâ kaynakta yanlışlıkla 5. salavatın mânâsıyla değiştirilmiş; mânâ eksik.")

# #13 sonu, #14'ü tanıtan Hasan-ı Basrî notu
S[14]["note"] = cut_tail(13, "Hasanî Basri (kaddasallahu sirrehu)’nun muhtesem salâvâti: \"kim ki âhirette Havz-i Kevser’den doya doya içmek istiyorsa bu salâvâti çokça okusun.\" buyurmuştur.") \
    .replace("Hasanî Basri", "Hasan-ı Basrî").replace("muhtesem salâvâti:", "muhteşem salâvâtı için")
S[14]["title"] = "Hasan-ı Basrî Hazretleri Salavatı"
issue(14, "Türkçe mânânın yalnızca ilk satırı var, devamı kaynakta eksik.")

latin_spill(15)
# #16'nın mânâsı #15'in kopyası; #16'nın gerçek mânâsı #17'nin alanında
cut_tail(16, "Seyyid Ahmed el Bedevî")
assert S[16]["turkish"].endswith(S[15]["turkish"])
S[16]["turkish"], S[17]["turkish"] = S[17]["turkish"], ""
issue(16, "Latin okunuşun sonu kaynakta kesik (“…Ver”).")
issue(17, "Türkçe mânâ kaynakta yok.")

S[21]["note"] = cut_tail(20, "İbni Hacer el Heytemî’nin, Salâvât-ı Şerîfe Câmi’asında, Rasûlullah (sallallahu aleyhi ve sellem)’den vârid bütün salâvâtları kendisinde toplayan, hadis-i Şerîf mesnedli ve en fâzilletli salâvât olduğunu belirttiği salâvât:") \
    .replace("fâzilletli", "faziletli").rstrip(":") + ". " + cut_tail(21, "Güzel bir salâvât-ı şerîfe.")
S[21]["title"] = "İbn Hacer el-Heytemî’nin Bildirdiği Salavat"

latin_spill(23)
S[24]["note"] = "İç sıkıntıları ve zorlukların aşılmasında şifâdır."
cut_tail(23, "Ebu'l-Hasen-eş-Şâzeli (kaddasallahu sırrehu)'ya âit Salâtu'n- Nuri'z- Zâtî: iç sıkıntıları ve zorlukların aşılmasında şifâdır.")
S[24]["title"] = "Salâtü’n-Nûri’z-Zâtî — Ebu’l-Hasan eş-Şâzelî"
cut_tail(24, "ŞEYHÜL HAZİN HAZRETLERİN'İN SALÂVATI GAYÂTÜ’L-HAYRÂT")
S[25]["title"] = "Gâyâtü’l-Hayrât — Şeyhü’l-Hazin Hazretleri Salavatı"
S[25]["latin"] += " " + S[25]["turkish"]; S[25]["turkish"] = ""
issue(25, "Türkçe mânâ kaynakta yok.")

# #27 içine gömülü Salâvât-ı Fethiyye -> ayrı salavat
t = S[27]["turkish"]; k = t.index("SALÂVÂT-I FETHİYYE")
fet = t[k:]; S[27]["turkish"] = t[:k].strip()
fet_note, fet_lat = fet.split("ikram olsun!", 1)
S[40] = {"id": 40, "title": "Salâvât-ı Fethiyye", "arabic": "", "latin": fet_lat.strip(), "turkish": "",
         "note": "Rasûlullah’ın (s.a.v.) doğduğu gece (Mevlid) 41 kere okunması tavsiye edilir.", "issues": []}

S[29]["note"] = ""
nar = cut_tail(28, "Salât-ı Nâriye- Salât-ı Kâmile: Sabah-akşam 11 defa okunmasında büyük faydalar olup hak ve hayr olan istekler için 4444 defa okunmasını İmam Kurtubî ve Haceri'l-Askalanî tavsiye etmişlerdir.")
cut_tail(29, "Gavsu'l-Azam Abdülkadîr Geylânî (kaddasallahu sırrehu)'nun Salâvâti'l-Kübrası:")
S[30]["title"] = "Salâvâtü’l-Kübrâ — Abdülkâdir Geylânî Hazretleri"
latin_spill(33)
cut_tail(33, "Gavsu'l-Azam Abdülkadîr Geylânî (kaddasallahu sırrehu)'nun salâvâtı:")
S[34]["title"] = "Abdülkâdir Geylânî Hazretleri Salavatı"
S[35]["latin"] += " " + S[35]["turkish"]; S[35]["turkish"] = ""
S[35]["note"] = "Esmâ ve sıfatlarla Peygamber Efendimiz’e (s.a.v.) salât ü selâm."
cut_tail(36, "Mevlânâ Halid-i Bağdadî")
S[36]["title"] = "Dert ve Devâ Adedince Salavat"
S[36]["note"] = "3 defa okunur; üçüncüsünde “kesîran kesîra” ile bitirilir."
S[36]["latin"] = S[36]["latin"].replace("(3 defa okunur) ", "").replace(" (Ücüncüsünde kesîran ile okunur) ", "\n")
S[37]["title"] = "Mevlânâ Hâlid-i Bağdâdî Hazretleri Salavatı"
t = S[37]["turkish"]; k = t.index("SALÂVÂT-I TESLİMAT")
tes = t[k:]; S[37]["turkish"] = t[:k].strip()
_, tes_lat = tes.split("ikram olsun!", 1)
S[41] = {"id": 41, "title": "Salâvât-ı Teslimât", "arabic": "", "latin": tes_lat.strip(), "turkish": "",
         "note": "Rasûlullah’ın (s.a.v.) doğduğu gece (Mevlid) 7 kere okunması tavsiye edilir.", "issues": []}

# #38: Arapça bozuk -> temiz yazım; Latin'in devamı Türkçe alanında
S[38]["arabic"] = "\n".join([
    "اللَّهُمَّ صَلِّ عَلَى سَيِّدِنَا مُحَمَّدٍ وَعَلَى آلِ سَيِّدِنَا مُحَمَّدٍ",
    "اللَّهُمَّ صَلِّ عَلَى قَائِدِنَا سَيِّدِنَا مُحَمَّدٍ وَعَلَى آلِ سَيِّدِنَا مُحَمَّدٍ",
    "اللَّهُمَّ صَلِّ عَلَى رَائِدِنَا سَيِّدِنَا مُحَمَّدٍ وَعَلَى آلِ سَيِّدِنَا مُحَمَّدٍ",
    "اللَّهُمَّ صَلِّ عَلَى بَدْرِ الدُّجَى سَيِّدِنَا مُحَمَّدٍ وَعَلَى آلِ سَيِّدِنَا مُحَمَّدٍ",
    "اللَّهُمَّ صَلِّ عَلَى شَمْسِ الضُّحَى سَيِّدِنَا مُحَمَّدٍ وَعَلَى آلِ سَيِّدِنَا مُحَمَّدٍ",
    "اللَّهُمَّ صَلِّ عَلَى نُورِ الْهُدَى سَيِّدِنَا مُحَمَّدٍ وَعَلَى آلِ سَيِّدِنَا مُحَمَّدٍ",
    "اللَّهُمَّ صَلِّ عَلَى عَبْدِكَ سَيِّدِنَا مُحَمَّدٍ وَعَلَى آلِ سَيِّدِنَا مُحَمَّدٍ",
    "اللَّهُمَّ صَلِّ عَلَى نَبِيِّنَا سَيِّدِنَا مُحَمَّدٍ وَعَلَى آلِ سَيِّدِنَا مُحَمَّدٍ",
    "اللَّهُمَّ صَلِّ عَلَى رَسُولِنَا وَأَكْرَمِنَا سَيِّدِنَا مُحَمَّدٍ وَعَلَى آلِ سَيِّدِنَا مُحَمَّدٍ",
    "اللَّهُمَّ صَلِّ عَلَى شَافِعِنَا وَشَافِعِ ذُنُوبِنَا سَيِّدِنَا مُحَمَّدٍ وَعَلَى آلِ سَيِّدِنَا مُحَمَّدٍ",
    "بِعَدَدِ مَا فِي عِلْمِ اللَّهِ صَلَاةً دَائِمَةً بِدَوَامِ مُلْكِ اللَّهِ وَعَلَى آلِهِ وَأَصْحَابِهِ وَأُمَّتِهِ أَجْمَعِينَ",
    "الصَّلَاةُ وَالسَّلَامُ عَلَى سَيِّدِ الْأَوَّلِينَ وَالْآخِرِينَ سَيِّدِنَا مُحَمَّدٍ صَلَوَاتُ الرَّحْمَٰنِ",
    "الْحَمْدُ لِلَّهِ رَبِّ الْعَالَمِينَ"])
latin_spill(38)
issue(38, "Türkçe mânâ ilk dört satırı kapsıyor; devamı kaynakta eksik.")

# #39: Arapça bozuk; mânânın ortasına İbn Arabî'nin Salavat-ı Kübrâ'sı gömülü
S[39]["arabic"] = "\n".join([
    "اللَّهُمَّ صَلِّ عَلَى مَنْ رُوحُهُ مِحْرَابُ الْأَرْوَاحِ وَالْمَلَائِكَةِ وَالْكَوْنِ",
    "اللَّهُمَّ صَلِّ عَلَى مَنْ هُوَ إِمَامُ الْأَنْبِيَاءِ وَالْمُرْسَلِينَ",
    "اللَّهُمَّ صَلِّ عَلَى مَنْ هُوَ إِمَامُ أَهْلِ الْجَنَّةِ وَعِبَادِ اللَّهِ الْمُؤْمِنِينَ"])
t = S[39]["turkish"]
a = t.index("Muhyiddin İbni Arabî'nin SALAVAT-ı KÜBRÂsı"); b = t.index("Katından gönderilenlerin")
kub = t[a:b]
S[39]["turkish"] = (t[:a] + t[b:]).strip()
S[39]["latin"] = S[39]["latin"].replace("Allhümme", "Allahümme").rstrip("…").strip() + "."
issue(39, "Üçüncü satırın (“imâmü ehli’l-cenneti…”) mânâsı kaynakta eksik.")
k_lat, rest = kub.split("Mânâsı:", 1)
k_tr, k_note = rest.split("Not:", 1)
S[42] = {"id": 42, "title": "Salavât-ı Kübrâ — Muhyiddin İbn Arabî Hazretleri", "arabic": "",
         "latin": k_lat.replace("Muhyiddin İbni Arabî'nin SALAVAT-ı KÜBRÂsı", "").strip(),
         "turkish": k_tr.strip(), "note": k_note.replace("Muhammedi Muhabbetle.. Kul İhvanî", "").strip(), "issues": []}

# --- Kesik mânâlar ---
for i, msg in [(1, "Türkçe mânânın sonu kaynakta kesik (Abdullah İbn Abbas kısmının mânâsı eksik)."),
               (2, "Türkçe mânânın sonu kaynakta kesik."), (3, "Türkçe mânânın sonu kaynakta kesik."),
               (30, "Türkçe mânânın sonu kaynakta kesik."), (31, "Türkçe mânânın sonu kaynakta kesik.")]:
    issue(i, msg)
S[1]["latin"] = S[1]["latin"].replace("(r.a.) a aittir.)", "(r.a.) aittir.)")
S[28]["latin"] = S[28]["latin"].replace("alâ ,Seyyidinâ", "alâ Seyyidinâ")

# --- Tekrarlı satır yapısındaki salavatları satırlara böl ---
def lines(i, pat):
    S[i]["latin"] = re.sub(r"\s+(?=" + pat + ")", "\n", S[i]["latin"]).strip()
lines(27, r"Essalâtü vesselâmü"); lines(40, r"Essalâtü vesselâmü"); lines(41, r"Essalâmü aleyke")
lines(35, r"Esselâtü vesselâmü|Allahümme salli alâ Muhammedin")
lines(38, r"Allahümme salli alâ|Bi adade|Es Salâtü|Elhamdülillahi")
lines(39, r"Allahümme salli"); lines(25, r"\d\) "); lines(8, r"(?!x)x")

# --- Araştırma ile tamamlananlar (tools/tamamlama.py) ---
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tamamlama
tamamlama.uygula(S)
import derleme
EKLENEN = derleme.uygula(S, os.path.join(os.path.dirname(os.path.abspath(SRC)), "derleme.txt"))
import ceviri_derleme
ceviri_derleme.uygula(S)
for s in S.values():
    s.setdefault("tamamlama", [])

# --- Genel temizlik ---
for s in S.values():
    for f in ("latin", "turkish", "note"):
        v = s[f]
        v = re.sub(r"[ \t]+", " ", v)
        v = re.sub(r"(\w)’l- (\w)", r"\1’l-\2", v)
        v = re.sub(r"\.\.(?!\.)", ".", v).replace("!.", "!")
        s[f] = v.strip()
    s["title"] = re.sub(r"\s*\(\d+\)$", "", s["title"]) if s["title"].startswith("Salavat-ı Şerife") else s["title"]

# Sıra: yeni salavatlar kaynaktaki yerlerine
order = list(range(1, 8)) + [43, 8, 9, 44] + list(range(10, 28)) + [40] + list(range(28, 38)) + [41, 38, 39, 42] + EKLENEN
data = [S[i] for i in order]
for s in data:
    if not s["turkish"] and not any("mânâ" in x.lower() for x in s["issues"]):
        s["issues"].append("Derlemede bu salavatın Türkçe mânâsı verilmemiş." if s.get("kaynak_no") else "Türkçe mânâ kaynakta yok.")
json.dump(data, open(OUT_JSON, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open(OUT_JS, "w", encoding="utf-8").write(
    "// Otomatik üretildi: salavatlar.json\nwindow.SALAVATLAR = " + json.dumps(data, ensure_ascii=False) + ";\n")
print(len(data), "salavat;", sum(bool(s["issues"]) for s in data), "tanesinde not var")
