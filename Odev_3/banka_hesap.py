class Hesap:
    """Bir banka hesabını temsil eden sınıf."""

    def __init__(self, sahip_adi, sahip_soyadi, tc_no, hesap_no, bakiye=0.0):
        self.sahip_adi = sahip_adi          # hesap sahibinin adı
        self.sahip_soyadi = sahip_soyadi    # hesap sahibinin soyadı
        self.tc_no = tc_no                  # hesap sahibinin kimliği
        self.hesap_no = hesap_no            # hesap numarası
        self.bakiye = bakiye                # güncel bakiye

    def para_yatir(self, tutar):
        if tutar <= 0:                      # tutar pozitif olmalıdır yoksa hata yazısı çıkartılır
            print("Hata: Yatırılacak tutar 0'dan büyük olmalıdır.")
            return False
        self.bakiye += tutar                # bakiyeyi girilen tutar kadar artırır
        print(f"{tutar:.2f} TL yatırıldı. Yeni bakiye: {self.bakiye:.2f} TL")
        return True

    def para_cek(self, tutar):
        if tutar <= 0:                      # tutar pozitif olmalıdır yoksa yazısı çıkartılır
            print("Hata: Çekilecek tutar 0'dan büyük olmalıdır.")
            return False
        if tutar > self.bakiye:             # çekilecek tutarın hesap bakiyesi ile durumu kontrol edilir
            print(f"Hata: Yetersiz bakiye! Mevcut bakiye: {self.bakiye:.2f} TL")
            return False
        self.bakiye -= tutar                # bakiyeyi girilen tutar kadar azaltır
        print(f"{tutar:.2f} TL çekildi. Yeni bakiye: {self.bakiye:.2f} TL")
        return True

    def bakiye_goruntule(self):
        print(f"Güncel bakiyeniz: {self.bakiye:.2f} TL")

    def bilgileri_goster(self):
        print(f"Hesap Sahibi : {self.sahip_adi} {self.sahip_soyadi}")
        print(f"TC Kimlik No : {self.tc_no}")
        print(f"Hesap No     : {self.hesap_no}")
        print(f"Bakiye       : {self.bakiye:.2f} TL")


def tutar_al(mesaj):
    """Kullanıcıdan geçerli bir sayı almayı programın çökmemesini ve düzgün şekilde çalışmasını sağlar"""
    try:
        return float(input(mesaj).replace(",", "."))  # virgülü noktaya çevirip string yapısını float yapısına dönüştürür
    except ValueError:                                # girilen değer sayı değilse çökmeyi engelleyip hata mesajı verir
        print("Hata: Lütfen geçerli bir sayı girin.")
        return None


def hesap_olustur():
    ad = input("Adınız: ").strip() # strip yapısı ile bilgiler düzenli şekilde alınır
    soyad = input("Soyadınız: ").strip()
    tc = input("TC Kimlik No: ").strip()
    hesap_no = input("Hesap No: ").strip()

    if not (ad and soyad and tc and hesap_no):      # tüm alanlar doldurulmamışsa hata mesajını verir ve hesap oluşturma kısmını tekrar döndürür
        print("Hata: Tüm alanlar doldurulmalıdır.")
        return None

    baslangic = tutar_al("Başlangıç bakiyesi (TL, boş bırakmak için 0 girin): ")
    if baslangic is None or baslangic < 0:          
        print("Hata: Geçerli bir başlangıç bakiyesi girmelisiniz.")
        return None

    print("Hesabınız başarıyla oluşturuldu!")
    return Hesap(ad, soyad, tc, hesap_no, baslangic)


def menu_goster():
    print("1 - Para Yatır")
    print("2 - Para Çek")
    print("3 - Bakiye Görüntüle")
    print("4 - Hesap Bilgileri")
    print("5 - Çıkış")


def main():
    hesap = None
    while hesap is None:                            # geçerli hesap oluşana kadar tekrar eder
        hesap = hesap_olustur()

    while True:                                     # kullanıcı çıkana kadar menüyü gösterir
        menu_goster()
        secim = input("Seçiminiz (1-5): ").strip()

        if secim == "1":
            tutar = tutar_al("Yatırılacak tutar (TL): ")
            if tutar is not None:
                hesap.para_yatir(tutar)
        elif secim == "2":
            tutar = tutar_al("Çekilecek tutar (TL): ")
            if tutar is not None:
                hesap.para_cek(tutar)
        elif secim == "3":
            hesap.bakiye_goruntule()
        elif secim == "4":
            hesap.bilgileri_goster()
        elif secim == "5":
            print("Hoşça kal")
            break                                   # döngüyü kırar 
        else:
            print("Geçersiz seçim! Lütfen 1-5 arasında bir sayı girin.") # istenilen harici bir değer girilmişse else yapısına girer ve hata mesajını döndürür


if __name__ == "__main__":
    main()
