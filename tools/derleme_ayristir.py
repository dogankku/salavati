"""kaynak/derleme.txt (Kul İhvânî derlemesi, ~200 kayıt) -> yapılandırılmış kayıtlar.

Dışa aktarımda sütunlar boşlukla birleşmiş ve kesme işaretleri '?' olmuş. Her kayıt
'N <başlık> <açıklama> <okunuş> <mânâ>' biçiminde; alanlar sezgisel olarak ayrılır,
sezginin yanıldığı kayıtlar tools/derleme_duzeltme.py içinde elle düzeltilir.
"""
import re, json, sys, unicodedata

LATIN_BAS = re.compile(
    r"(?<![\wâîû])(?:\"\s*)?(?:Bismill[aâ]hirrahm|BİSMİLLAH|All[aâ]+h[uü]m+e|ALLAHumme|ALLAHümme|Allhümme|Allahhumme|"
    r"Ess?al[aâ]t[üu]|Esselat|Salav[aâ]tull[aâ]hi ve mel|Sallall[aâ]h[üu] al[aâ] seyy|Lebbeyk|İnnall|İnne ve|innellahe|cezallah|Elf[üu] elfi|"
    r"La ilahe illa ente|Essal[aâ]m[üu] aleyke)", re.I)
TR_BAS = re.compile(
    r"\"?\s*(?:İmam Muhammed İslam tercüme etmiştir\.|Ahmed1 tercüme etmiştir\.)"
    r"|(?:\"\s*|\s)(?=[“\"]?(?:Ey\s+)?(?:ALLAH|Allah)(?:’|'|\?)?\s*(?:ı|i|I)m\b)"
    r"|(?:\"\s*|\s)(?=ALLAHU Teâlâ|ALLAH Teâlâ nın|Ey Rabbim|Rahman ve Rahim olan ALLAH|Salat ve Selam senin|"
    r"Allah Efendimiz|Allah bizden|Sana binlerce|Muhakkak ki Allah|Salatü selam, iki|Allahın \(c\.c\)|"
    r"Ey ALLAH|Allahım|ALLAHım|Allhım|Rabbimiz!)")
CEVIRMEN = re.compile(r"(İmam Muhammed İslam|Ahmed1) tercüme etmiştir")


def duz(s):
    s = unicodedata.normalize("NFD", s.lower().replace("ı", "i"))
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z]", "", s)


def temizle(s):
    # Dışa aktarımda kesme işaretleri ve tırnaklar '?' olmuş: harf?harf -> kesme
    s = re.sub(r"(?<=[^\W\d_])\?(?=[^\W\d_])", "’", s)
    s = s.replace("Teâlâ? nın", "Teâlâ’nın").replace("Rabbı?nın", "Rabbı’nın")
    s = re.sub(r"(^|\s)\?(?=\s?[^\W\d_])", r"\1“", s)
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s.strip().strip('"').strip()


def ayristir(metin):
    # Kayıt numaraları sıralı ilerler (59 yok); satır başındaki başka sayılar kayıt değildir
    adaylar = [(m.start(), int(m.group(1)), m.end()) for m in re.finditer(r"(?m)^(\d{1,3}) ", metin)]
    secili, son = [], 0
    for bas, no, govde_bas in adaylar:
        if son < no <= son + 2:
            secili.append((bas, no, govde_bas)); son = no
    kayitlar = []
    for j, (bas, no, govde_bas) in enumerate(secili):
        govde = metin[govde_bas: secili[j + 1][0] if j + 1 < len(secili) else len(metin)]
        m = LATIN_BAS.search(govde)
        bas = m.start() if m else len(govde)
        on, kalan = govde[:bas], govde[bas:]
        cev = CEVIRMEN.search(kalan)
        t = TR_BAS.search(kalan, 30)
        tr_bas = min([x for x in [cev.start() if cev else None, t.start() if t else None] if x is not None], default=len(kalan))
        latin, mana = kalan[:tr_bas], kalan[tr_bas:]
        mana = CEVIRMEN.sub("", mana)
        kayitlar.append({"no": no, "on": temizle(on), "latin": temizle(latin), "mana": temizle(mana),
                         "cevirmen": cev.group(1) if cev else ""})
    return kayitlar


if __name__ == "__main__":
    k = ayristir(open(sys.argv[1], encoding="utf-8").read())
    json.dump(k, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for r in k:
        print(r["no"], "|", r["on"][:70].replace("\n", " "), "|", r["latin"][:45].replace("\n", " "), "|", r["mana"][:40].replace("\n", " "))
