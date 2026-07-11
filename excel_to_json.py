from pathlib import Path
import json, re, unicodedata
from openpyxl import load_workbook

EXCEL_DOSYASI = "son 8 yıl ana safya.xlsx"
CIKTI_DOSYASI = "data/liseler.json"
SURUM = "2026.07.11.1"

def temizle(v):
    if isinstance(v, str):
        v = v.strip()
        if v in ("", "-", "—", "–"):
            return None
    return v

def slug(text):
    text = str(text or "")
    ceviri = str.maketrans("İıŞşĞğÜüÖöÇç", "IiSsGgUuOoCc")
    text = text.translate(ceviri)
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()

wb = load_workbook(EXCEL_DOSYASI, data_only=True, read_only=True)
ws = wb[wb.sheetnames[0]]

liseler = []
for row in ws.iter_rows(min_row=5, values_only=True):
    r = list(row) + [None] * max(0, 30-len(row))
    if not temizle(r[5]):
        continue
    okul = {
        "sira": temizle(r[1]),
        "tercih_kodu_2026": temizle(r[2]),
        "il": temizle(r[3]),
        "ilce": temizle(r[4]),
        "okul_adi": temizle(r[5]),
        "okul_turu": temizle(r[6]),
        "alan_adi": temizle(r[7]),
        "ogretim_suresi": temizle(r[8]),
        "ogretim_sekli": temizle(r[9]),
        "pansiyon_durumu": temizle(r[10]),
        "yabanci_dil": temizle(r[11]),
        "kontenjan": {"2025": temizle(r[12]), "2026": temizle(r[13])},
        "yillar": {}
    }
    for i, yil in enumerate(range(2018, 2026)):
        okul["yillar"][str(yil)] = {
            "taban_puan": temizle(r[14+i*2]),
            "yuzdelik_dilim": temizle(r[15+i*2])
        }
    okul["id"] = "-".join([
        slug(okul["il"]), slug(okul["ilce"]), slug(okul["okul_adi"]),
        slug(okul["yabanci_dil"]), slug(okul["ogretim_suresi"])
    ])
    liseler.append(okul)

Path(CIKTI_DOSYASI).parent.mkdir(parents=True, exist_ok=True)
veri = {
    "meta": {
        "surum": SURUM,
        "kaynak_dosya": EXCEL_DOSYASI,
        "toplam_kayit": len(liseler),
        "yillar": list(range(2018, 2026))
    },
    "liseler": liseler
}
Path(CIKTI_DOSYASI).write_text(
    json.dumps(veri, ensure_ascii=False, separators=(",", ":")),
    encoding="utf-8"
)
print(f"{len(liseler)} kayıt yazıldı: {CIKTI_DOSYASI}")
