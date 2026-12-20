from collections import deque

aptek_novbesi = deque()


def dermana_yaz(ad, derman_adi):
    ad = ad.strip().title()
    derman_adi = derman_adi.strip()
    aptek_novbesi.append({"ad": ad, "derman": derman_adi})
    print(f"{ad} növbəyə yazıldı. Dərman: {derman_adi}")


def derman_ver():
    if not aptek_novbesi:
        print("Növbədə heç kim yoxdur.")
        return

    adam = aptek_novbesi.popleft()
    print(f"{adam['ad']} '{adam['derman']}' dərmanını aldı və növbədən çıxdı.")


def siyahiya_bax():
    if not aptek_novbesi:
        print("Aptekdə hazırda növbə boşdur.")
        return

    print("Aptekdəki növbə:")
    for sira, adam in enumerate(aptek_novbesi, start=1):
        print(f"{sira}. {adam['ad']} - {adam['derman']}")


def menyu():
    while True:
        print("\nAptek növbəsi")
        print("1. Növbəyə əlavə et")
        print("2. İlk müştəriyə dərman ver")
        print("3. Növbəni göstər")
        print("0. Çıxış")

        secim = input("Seçiminiz: ").strip()

        if secim == "1":
            ad = input("Ad: ").strip()
            derman = input("Dərman adı: ").strip()
            if ad and derman:
                dermana_yaz(ad, derman)
            else:
                print("Ad və dərman boş qala bilməz.")

        elif secim == "2":
            derman_ver()

        elif secim == "3":
            siyahiya_bax()

        elif secim == "0":
            print("Proqram bitdi.")
            break

        else:
            print("Düzgün seçim edin.")


if __name__ == "__main__":
    menyu()
