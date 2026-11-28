import string  # noktalama işaretlerinin listesini almak için string modülünü içe aktarır


def turkce_kucult(metin):
    """Metni Türkçe kurallarına uygun şekilde küçük harfe çevirir."""
    metin = metin.replace("I", "ı")  # büyük I harfini Türkçe küçük ı yapar
    metin = metin.replace("İ", "i")  # büyük İ harfini küçük i yapar
    return metin.lower()  # kalan tüm harfleri standart yöntemle küçültür


def kelimeleri_ayir(metin):
    noktalama = string.punctuation + "“”‘’…"  # temizlenecek noktalama karakterleri ek olarak ascıı de olmayan noktalamaların eklenmiş hali
    kelimeler = []  # temizlenmiş kelimeleri tutacak boş liste
    for parca in turkce_kucult(metin).split():  # küçültülmüş metni boşluklardan böler
        temiz = parca.strip(noktalama)  # kelimenin başındaki vesonundaki noktalamayı siler
        if temiz:  # temizledikten sonra boş kalıp kalmadığını kontrol eder
            kelimeler.append(temiz)  # kelimeyi listeye ekler
    return kelimeler  # kelime listesini geri döndür


def kelime_frekansi(kelimeler):
    sayac = {}  # tekrar sayısını tutacak boş sözlük
    for kelime in kelimeler: 
        sayac[kelime] = sayac.get(kelime, 0) + 1  # mevcut sayıyı alır ve 1 artırır kelime ile ilk kez karşılaşılıyorsa 0 değerini döndürür ve sözlüğe 1 değeriyle eklenir
    return sayac  # oluşan sözlüğü geri döndürür


def istatistikleri_hesapla(metin):
    kelimeler = kelimeleri_ayir(metin)  # metni temiz kelime listesine çevirir
    frekans = kelime_frekansi(kelimeler)  # kelime tekrar sayılarını hesaplar
    en_uzun = max((len(k) for k in kelimeler), default=0)  # en uzun kelimenin uzunluğunu tutar liste boşsa default yapısıyla 0 olarak tutar
    return {  # sonuçları tek sözlükte toplar
        "kelime_sayisi": len(kelimeler),  # toplam kelime sayısı
        "karakter_sayisi": len(metin),  # boşluklar dahil toplam karakter sayısı
        "en_uzun_kelime": en_uzun,  # en uzun kelimenin uzunluğu
        "frekans": frekans,  # her kelimenin tekrar sayısı
    }


def main():
    metin = input("Bir cümle veya paragraf girin: ")  # kullanıcıdan metni alır

    if not metin.strip():  # metin boşsa veya sadece boşluksa if yapısına girer
        print("Boş metin girdiniz, istatistik hesaplanamadı.") 
        return 

    sonuc = istatistikleri_hesapla(metin)  

    print(f"Toplam kelime sayısı          : {sonuc['kelime_sayisi']}")  # kelime sayısını yazdırır
    print(f"Toplam karakter (boşluk dahil): {sonuc['karakter_sayisi']}")  # karakter sayısını yazdırır
    print(f"En uzun kelimenin uzunluğu    : {sonuc['en_uzun_kelime']}")  # en uzun kelime uzunluğunu yazdırır

    print("\nKelime tekrar sayıları:") 
    # sözlüğü önce çoktan aza sıralar eşitlik varsa alfabetik sıraya göre sıralar
    sirali = sorted(sonuc["frekans"].items(), key=lambda cift: (-cift[1], cift[0]))
    for kelime, adet in sirali:  # her kelime-adet çiftini gez
        print(f"  {kelime:<15} : {adet}")  # kelimeyi ve tekrar sayısını hizalı yazdırmayı sağlar 
