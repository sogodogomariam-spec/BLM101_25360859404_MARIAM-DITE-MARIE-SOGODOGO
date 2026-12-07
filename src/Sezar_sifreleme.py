def sifrele(metin, anahtar):
    sonuc = ""
    for karakter in metin:
        if 'A' <= karakter <= ' Z':
            yeni_deger = (ord(karakter)- ord('A') + anahtar) % 26
            yeni_karakter = chr(yeni_deger + ord(' A'))
            sonuc += yeni_karakter
        elif 'a' <= karakter <= 'z':
            yeni_deger = (ord(karakter) - ord('a') + anahtar) % 26
            yeni_karakter = chr(yeni_deger + ord('a'))
            sonuc += yeni_karakter
        else:
            sonuc += karakter
            return sonuc
