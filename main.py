
print("===== RESTORAN REZERVASYON SİSTEMİ =====")

masalar = [False, False, False, False, False]

while True:
    print("\n1- Masaları Görüntüle")
    print("2- Rezervasyon Yap")
    print("3- Rezervasyon İptal Et")
    print("4- Çıkış")

    secim = input("İşlem seçiniz: ")

    if secim == "1":
        for i in range(5):
            if masalar[i] == False:
                print(f"Masa {i+1}: Boş")
            else:
                print(f"Masa {i+1}: Dolu")

    elif secim == "2":
        masa = int(input("Masa numarası giriniz (1-5): "))

        if masa < 1 or masa > 5:
            print("Geçersiz masa numarası!")
        elif masalar[masa-1] == False:
            masalar[masa-1] = True
            print("Rezervasyon başarılı!")
        else:
            print("Bu masa zaten dolu!")

    elif secim == "3":
        masa = int(input("İptal edilecek masa numarası: "))

        if masa < 1 or masa > 5:
            print("Geçersiz masa numarası!")
        elif masalar[masa-1] == True:
            masalar[masa-1] = False
            print("Rezervasyon iptal edildi.")
        else:
            print("Bu masa zaten boş!")

    elif secim == "4":
        print("Sistem kapatılıyor...")
        break

    else:
        print("Geçersiz işlem!")
