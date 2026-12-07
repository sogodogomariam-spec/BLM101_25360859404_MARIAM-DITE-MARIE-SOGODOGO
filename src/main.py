from ascii_donusturucu import ascii_donusturucu
from Sezar_sifreleme import sifrele
from Sezar_sifrecozme import sifre_coz

while True:
    print("\n===== METIN ISLEME SISTEMI=====")
    print("1 - ASCII Donusturme")
    print("2 - Sezar Sifreleme")
    print("3 - Sezar sifre Cozme")
    print("4 - Cikis")

    secim = input("Seciminizi yapiniz: ")
    if secim == "1":
        metin = input ("Bir metin giriniz: ")
        ascii_donusturucu(metin)
    elif secim == "2":
        metin = input("Bir metin giriniz: ")
        anahtar = int(input("Sifreleme anahtar girin: "))
        sonuc = sifrele(metin, anahtar)
        print("Sifreli metin: ", sonuc)
    elif secim == "3":
        metin = input("Sifreli metin girin: ")
        anahtar = int(input("Sifreleme anahtarini girin: "))
        sonuc = sifre_cozm(metin, anahtar)
        print("Cozulmus metin:", sonuc)
    elif secim == "4":
        print("Programdan cikiliyor...")
        break
    else:
        print("Gecersiz secim!")