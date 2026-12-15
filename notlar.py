# [PROJE 1 — BAŞLANGIÇ ŞABLONU]
isimler = ["Ayşe", "Mehmet", "Zeynep", "Can", "Elif", "Burak"]
notlar = [82, 54, 100, 71, 65, 48]
devamsizliklar = [4, 6, 2, 12, 8, 15]

# TODO 1: zip() ve enumerate() ile öğrencileri 1'den başlayarak listeleyin.
for sira, (isim, notu, devamsizlik) in enumerate(zip(isimler, notlar, devamsizliklar), start=1):
    print(f"{sira}. {isim} - Not: {notu}, Devamsızlık: {devamsizlik}")

# TODO 2: List Comprehension ile geçenleri (not >= 60 ve devamsızlık <= 10) bulun.
gecenler = [ogrenci for ogrenci in zip(isimler, notlar, devamsizliklar) if ogrenci[1] >= 60 and ogrenci[2] <= 10]

# TODO 3: sum(), any(), all() kullanarak istatistikleri hesaplayın (boş liste koruması ekleyin).
ortalama = 0.0
tam_puan_var_mi = False
tum_notlar_gecerli_mi = False
if notlar:
    ortalama = sum(notlar) / len(notlar)
    tam_puan_var_mi = any(notu == 100 for notu in notlar)
    tum_notlar_gecerli_mi = all(0 <= notu <= 100 for notu in notlar)

print(f"\nGeçenler: {gecenler}")
print(f"Sınıf Ortalaması: {ortalama:.2f} | Tam Puan Var mı?: {tam_puan_var_mi} | Tüm Notlar Geçerli mi?: {tum_notlar_gecerli_mi}")
