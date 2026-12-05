import json
from datetime import date

DOSYA = "kitaplar.json"
TURLER = ["Roman", "Hikaye", "Şiir", "Bilim", "Tarih", "Diğer"]


def yukle():
    """Kayıtlı kitapları dosyadan okur."""
    try:
        with open(DOSYA, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []  # ilk çalıştırmada dosya yoktur
    except json.JSONDecodeError:
        print("Hata: Kayıt dosyası bozuk. Dosyayı kontrol edin.")
        raise SystemExit


def kaydet(kitaplar):
    """Kitapları dosyaya yazar."""
    with open(DOSYA, "w", encoding="utf-8") as f:
        json.dump(kitaplar, f, ensure_ascii=False, indent=4)


def numara_al(mesaj, en_fazla):
    """1 ile en_fazla arasında bir sayı girilene kadar sorar."""
    while True:
        try:
            numara = int(input(mesaj))
        except ValueError:
            print("Hata: Lütfen bir tam sayı girin.")
            continue
        if 1 <= numara <= en_fazla:
            return numara
        print("Hata: 1 ile", en_fazla, "arasında bir sayı girin.")


def ekle(kitaplar):
    ad = input("Kitap adı: ").strip()
    yazar = input("Yazar: ").strip()
    if ad == "" or yazar == "":
        print("Hata: Kitap adı ve yazar boş olamaz.")
        return
    for i, tur in enumerate(TURLER, start=1):
        print(i, "-", tur)
    secim = numara_al("Tür numarası: ", len(TURLER))
    kitaplar.append({
        "ad": ad,
        "yazar": yazar,
        "tur": TURLER[secim - 1],
        "sayfa": numara_al("Sayfa sayısı: ", 10000),
        "tarih": str(date.today()),
    })
    kaydet(kitaplar)
    print("Kitap eklendi.")


def listele(kitaplar):
    if len(kitaplar) == 0:
        print("Henüz kitap yok.")
        return
    for i, k in enumerate(kitaplar, start=1):
        print(f"{i}) {k['ad']} - {k['yazar']} | {k['tur']} | {k['sayfa']} sayfa | {k['tarih']}")


def sil(kitaplar):
    listele(kitaplar)
    if len(kitaplar) == 0:
        return
    numara = numara_al("Silinecek numara: ", len(kitaplar))
    silinen = kitaplar.pop(numara - 1)
    kaydet(kitaplar)
    print(silinen["ad"], "silindi.")


def ozet(kitaplar):
    toplam = 0
    dagilim = {}
    for k in kitaplar:
        toplam += k["sayfa"]
        dagilim[k["tur"]] = dagilim.get(k["tur"], 0) + 1
    for tur, adet in dagilim.items():
        print(f"{tur}: {adet} kitap")
    print(f"TOPLAM: {len(kitaplar)} kitap, {toplam} sayfa")


def menu():
    kitaplar = yukle()
    while True:
        print("\n--- KİTAP OKUMA TAKİP ---")
        print("1) Ekle  2) Listele  3) Sil  4) Özet  5) Çıkış")
        secim = input("Seçiminiz: ").strip()
        if secim == "1":
            ekle(kitaplar)
        elif secim == "2":
            listele(kitaplar)
        elif secim == "3":
            sil(kitaplar)
        elif secim == "4":
            ozet(kitaplar)
        elif secim == "5":
            print("Güle güle!")
            break
        else:
            print("Geçersiz seçim.")


menu()
