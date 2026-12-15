# [PROJE 3 — BAŞLANGIÇ ŞABLONU]
import logging
import time
import unittest
from functools import wraps

# Logging yapılandırması
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger("denetim")

# TODO 1: SifreHatasi, KisaSifreHatasi, ZayifSifreHatasi sınıflarını tanımlayın.
class SifreHatasi(Exception):
    pass

class KisaSifreHatasi(SifreHatasi):
    pass

class ZayifSifreHatasi(SifreHatasi):
    pass

# TODO 2: @denetim_izle dekoratörünü yazın (@wraps ve return sonuc unutulmamalı).
def denetim_izle(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        baslangic = time.time()
        try:
            sonuc = func(*args, **kwargs)
            bitis = time.time()
            logger.info(f"{func.__name__} çağrıldı. Sonuç: {sonuc} | Süre: {bitis - baslangic:.6f} saniye")
            return sonuc
        except Exception as e:
            bitis = time.time()
            logger.error(f"{func.__name__} hata fırlattı: {type(e).__name__} | Süre: {bitis - baslangic:.6f} saniye")
            raise e
    return wrapper

# TODO 3: @denetim_izle ile süslenmiş sifre_dogrula(sifre: str) -> bool fonksiyonunu yazın.
@denetim_izle
def sifre_dogrula(sifre: str) -> bool:
    if not sifre:
        raise ValueError("Şifre boş olamaz.")

    if len(sifre) < 8:
        raise KisaSifreHatasi("Şifre en az 8 karakter olmalıdır.")

    # En az 1 rakam ve 1 büyük harf içeriyor mu kontrolü
    buyuk_harf_var = any(c.isupper() for c in sifre)
    rakam_var = any(c.isdigit() for c in sifre)

    if not buyuk_harf_var or not rakam_var:
        raise ZayifSifreHatasi("Şifre en az bir büyük harf ve bir rakam içermelidir.")

    return True

# TODO 4: unittest.TestCase sınıfı ile en az 4 birim testi yazıp çalıştırın.
class SifreTest(unittest.TestCase):
    def test_gecerli_sifre(self):
        # 8 karakterden uzun, büyük harf ve rakam var
        self.assertTrue(sifre_dogrula("GecerliSifre123"))

    def test_kisa_sifre(self):
        # 8 karakterden kısa şifre testi
        with self.assertRaises(KisaSifreHatasi):
            sifre_dogrula("Ab1")

    def test_zayif_sifre_rakamsiz(self):
        # Büyük harf var ama rakam yok
        with self.assertRaises(ZayifSifreHatasi):
            sifre_dogrula("SadeceHarfler")

    def test_tam_sinir_durumu(self):
        # Tam 8 karakter, büyük harf ve rakam içeren geçerli şifre sınır kontrolü
        self.assertTrue(sifre_dogrula("Sifre123"))

if __name__ == '__main__':
    unittest.main(argv=[''], verbosity=2, exit=False)
