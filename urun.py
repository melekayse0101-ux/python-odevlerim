import json
from collections import defaultdict
from pathlib import Path

bugunku_satislar = [
    ("Latte", "Kahve", 120.0),
    ("Cheesecake", "Tatlı", 160.0),
    ("Filtre Kahve", "Kahve", 95.0),
    ("Limonata", "Soğuk İçecek", 85.0),
    ("Kruvasan", "Fırın", 110.0),
    ("Latte", "Kahve", 120.0),
    ("Brownie", "Tatlı", 140.0),
    ("Ice Americano", "Soğuk İçecek", 115.0),
    ("Çay", "Sıcak İçecek", 45.0),
]

dunku_urunler = {"Latte", "Filtre Kahve", "Cheesecake", "Çay", "Türk Kahvesi"}

# TODO 1: defaultdict(float) ile kategori bazlı toplam ciroyu hesaplayın.
defaultdict_ciro = defaultdict(float)
for urun, kategori, fiyat in bugunku_satislar:
    defaultdict_ciro[kategori] = defaultdict_ciro[kategori] + fiyat

# Toplam ciro tek sefer yazdırılıyor
print("Toplam Ciro:", sum(defaultdict_ciro.values()))

# TODO 2: sorted() ve lambda ile en çok kazandıran ilk 3 kategoriyi bulun.
sorted_ciro = sorted(defaultdict_ciro.items(), key=lambda x: x[1], reverse=True)
en_cok_kazanan_kategoriler = sorted_ciro[:3]

# TODO 3: set kesişim (&) ve fark (-) ile sabit ve yeni satılan ürünleri bulun.
bugunku_urunler = set(urun for urun, _, _ in bugunku_satislar)

sabit_urunler = dunku_urunler & bugunku_urunler
dunden_kalan_satilmayanlar = dunku_urunler - bugunku_urunler
yeni_satilan_urunler = bugunku_urunler - dunku_urunler

print(f"Her İki Günde de Satılan Sabit Ürünler (&): {sabit_urunler}")
print(f"Dün Satılan Ancak Bugün Satılmayan Ürünler: {dunden_kalan_satilmayanlar}")
print(f"Sadece Bugün Satılan Yeni Ürünler (-): {yeni_satilan_urunler}")

# TODO 4: Özeti 'gun_sonu.json' dosyasına kaydedip geri okuyun.
with open("gun_sonu.json", "w", encoding="utf-8") as dosya:
    json.dump(sorted_ciro, dosya, ensure_ascii=False, indent=4)
with open("gun_sonu.json", "r", encoding="utf-8") as dosya:
    gun_sonu_json = json.load(dosya)
    print("gün sonu içeriği:", gun_sonu_json)
