# [PROJE 5 — BAŞLANGIÇ ŞABLONU]
from abc import ABC, abstractmethod

# TODO 1: KargoStratejisi soyut temel sınıfını tanımlayın.
class KargoStratejisi(ABC):
    @abstractmethod
    def ucret_hesapla(self, agirlik_kg: float, mesafe_km: float) -> float:
        pass


# TODO 2: StandartKargo ve EkspresKargo alt sınıflarını yazın.
class StandartKargo(KargoStratejisi):
    def ucret_hesapla(self, agirlik_kg: float, mesafe_km: float) -> float:
        return 25 + (agirlik_kg * 5) + (mesafe_km * 0.10)

class EkspresKargo(KargoStratejisi):
    def ucret_hesapla(self, agirlik_kg: float, mesafe_km: float) -> float:
        return 60 + (agirlik_kg * 12) + (mesafe_km * 0.25)

# TODO 3: Siparis sınıfını yazın ve çalışma zamanında strateji değiştirerek test edin.
class Siparis:
    def __init__(self, agirlik_kg: float, mesafe_km: float, kargo_stratejisi: KargoStratejisi):
        self.agirlik_kg = agirlik_kg
        self.mesafe_km = mesafe_km
        self.kargo_stratejisi = kargo_stratejisi

    def kargo_ucretini_hesapla(self) -> float:
        return self.kargo_stratejisi.ucret_hesapla(self.agirlik_kg, self.mesafe_km)

siparis = Siparis(agirlik_kg=5, mesafe_km=100, kargo_stratejisi=StandartKargo())
print("Standart Kargo Ücreti:", siparis.kargo_ucretini_hesapla())

siparis.kargo_stratejisi = EkspresKargo()
print("Ekspres Kargo Ücreti:", siparis.kargo_ucretini_hesapla())
