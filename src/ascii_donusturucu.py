def ascii_donusturucu(metin):
    for karakter in metin:
        ascii_deger = ord(karakter)
        ikilik_deger= format(ascii_deger, "08b")
        print("karakter:", karakter)
        print("ASCII (10):", ascii_deger)
        print("ASCII (2):", ikilik_deger)
        print("-----------------------------")
