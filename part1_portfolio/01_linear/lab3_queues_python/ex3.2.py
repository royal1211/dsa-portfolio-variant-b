from collections import deque

yasli_novbesi = deque()
normal_novbe = deque()


def sernisin_elave_et(ad, yas):
    ad = ad.strip().title()
    sernisin = {"ad": ad, "yas": yas}

    if yas > 65:
        yasli_novbesi.append(sernisin)
        print(f"{ad} ({yas} yaş) prioritet növbəsinə əlavə olundu.")
    else:
        normal_novbe.append(sernisin)
        print(f"{ad} ({yas} yaş) normal növbəyə əlavə olundu.")


def avtobusa_min():
    if yasli_novbesi:
        sernisin = yasli_novbesi.popleft()
        print(f"Prioritet sərnişin avtobusa mindi: {sernisin['ad']} ({sernisin['yas']} yaş)")
    elif normal_novbe:
        sernisin = normal_novbe.popleft()
        print(f"Normal növbədən sərnişin avtobusa mindi: {sernisin['ad']} ({sernisin['yas']} yaş)")
    else:
        print("Dayanacaqda heç kim yoxdur.")


def siyahini_goster():
    print("\nPrioritet növbə (65 yaşdan yuxarı):")
    if yasli_novbesi:
        for i, s in enumerate(yasli_novbesi, start=1):
            print(f"{i}. {s['ad']} - {s['yas']} yaş")
    else:
        print("Boşdur.")

    print("\nNormal növbə:")
    if normal_novbe:
        for i, s in enumerate(normal_novbe, start=1):
            print(f"{i}. {s['ad']} - {s['yas']} yaş")
    else:
        print("Boşdur.")


def menyu():
    while True:
        print("\nAvtobus dayanacağı növbəsi")
        print("1. Sərnişin əlavə et")
        print("2. Növbəti sərnişini avtobusa mindir")
        print("3. Sərnişin siyahısına bax")
        print("0. Çıxış")

        secim = input("Seçiminiz: ").strip()

        if secim == "1":
            ad = input("Ad: ").strip()
            yas_metni = input("Yaş: ").strip()

            if not ad or not yas_metni.isdigit():
                print("Adı və düzgün yaşı daxil edin.")
                continue

            sernisin_elave_et(ad, int(yas_metni))

        elif secim == "2":
            avtobusa_min()

        elif secim == "3":
            siyahini_goster()

        elif secim == "0":
            print("Proqram bitdi.")
            break

        else:
            print("Düzgün seçim edin.")


if __name__ == "__main__":
    menyu()
