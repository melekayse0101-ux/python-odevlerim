# [PROJE 4 — BAŞLANGIÇ ŞABLONU]
from dataclasses import dataclass, field

# TODO 1: @dataclass(order=True) ile Kitap sınıfını ve __post_init__ doğrulamasını yazın.
@dataclass(order=True)
class Kitap:
    baslik: str
    yazar: str
    yayinevi: str
    sayfa_sayisi: int


    def __post_init__(self):
        if self.sayfa_sayisi < 0:
            raise ValueError("Sayfa sayısı negatif olamaz.")


# TODO 2: Kutuphane sınıfını (@property kitaplar -> tuple, @property toplam_sayfa, en_kalin_kitap) yazın.
class Kutuphane:
    def __init__(self, kitaplar: list[Kitap] = None):
        self._kitaplar = tuple(kitaplar) if kitaplar is not None else ()

    def ekle(self, kitap: Kitap):
        self._kitaplar += (kitap,)

    @property
    def toplam_sayfa(self):
        return sum(kitap.sayfa_sayisi for kitap in self._kitaplar)

    @property
    def kitaplar(self):
        return self._kitaplar

    @property
    def en_kalin_kitap(self):
        if not self._kitaplar:
            return None
        return max(self._kitaplar, key=lambda k: k.sayfa_sayisi)


# TODO 3: En az 3 kitap ekleyip toplam sayfa, en kalın kitap ve negatif sayfa hatasını test edin.
kutuphane = Kutuphane()
k1 = Kitap(sayfa_sayisi=2260, baslik="gusut", yazar="melek", yayinevi="melekev")
kutuphane.ekle(k1)

k2 = Kitap(sayfa_sayisi=150, baslik="aliço", yazar="melekcag", yayinevi="melinto")
kutuphane.ekle(k2)

k3 = Kitap(sayfa_sayisi=420, baslik="jon", yazar="melekayse", yayinevi="meliko")
kutuphane.ekle(k3)

print("kitaplar(tuple):", kutuphane.kitaplar)
print("toplam sayfa:", kutuphane.toplam_sayfa)
print("en kalın kitap:", kutuphane.en_kalin_kitap)

# Negatif sayfa hatası testi
print("\n Negatif Sayfa Sayısı Testi ")
try:
    hatali_kitap = Kitap(sayfa_sayisi=-10, baslik="Geçersiz", yazar="Yazar", yayinevi="Yayınevi")
except ValueError as e:
    print("Yakalanan Hata:", e)
