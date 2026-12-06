# Kampüs Kafesi

HSD Backend · 4. hafta ekip projesi. Kampüsteki bir kafenin konsoldan çalışan sipariş sistemi: menü, sipariş, ödeme ve fiş.

Bu proje **bilerek eksik**: program baştan sona çalışıyor ama bazı kurallar görev olarak boş bırakıldı. Herkes bir görev alır ve kendi PR'ı ile ekler.

- Görevler: [GOREVLER.md](GOREVLER.md)
- Bu hafta öğrendiklerimiz: sınıf ve nesne, `@dataclass`, kalıtım, soyut sınıf (`ABC`, `@abstractmethod`), `Enum`, `@property`, kendi hata sınıflarımız

## Nasıl çalıştırılır? (Windows)

Python 3.12 ya da üstü gerekir. Proje klasöründe sırayla:

```powershell
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

macOS/Linux'ta farklı olan satır: `source .venv/bin/activate`.

## Testler

```powershell
pytest -q
ruff check .
```

Görevlerin testleri hazırdır ama `@pytest.mark.skip` ile kapalıdır. Görevi bitirince testin üstündeki o satırı silersiniz; test geçiyorsa görev tamamdır.

## Şu anki çıktı

Görevler yapılmadan program çalışır, eksik yerlerde hangi görevin beklendiğini söyler:

```text
=== Kampüs Kafesi ===
(data/menu.json henüz okunmuyor, yedek menü kullanılıyor: K4 görevi bekliyor)
...
Sipariş toplamı: — (K3 görevi bekliyor)
Ödeme: 1) Nakit  2) Kart  3) Öğrenci kartı > 2
  Bu ödeme yöntemi henüz yok (K1 görevi: kartla ödeme henüz yok). Başka bir yöntem seçin.
...
Receipt(method='Nakit', amount=0.0, change=50.0, note='')
Sipariş durumu: Alındı (ilerlemiyor: K5 görevi bekliyor)
```

## Hedef: görevler bitince

```text
Müşteri adı (bitirmek için boş Enter): Şeyma
Öğrenci mi? (e/h): e

Menü:
   1. Çay               15.00 TL
   2. Türk kahvesi      45.00 TL
   ...
  10. Kurabiye          30.00 TL
Ürün numarası ve adet yazın (ör. 1 2). Bitirmek için boş Enter'a basın.
> 2 2
  + 2 x Türk kahvesi
> 7
  + 1 x Poğaça
>
Sipariş toplamı: 115.00 TL
Ödeme: 1) Nakit  2) Kart  3) Öğrenci kartı > 3

--- Kampüs Kafesi ---
Ödeme: Öğrenci kartı
Tutar: 103.50 TL
Not: %10 öğrenci indirimi
Sipariş durumu: Alındı → Hazırlanıyor → Hazır

Müşteri adı (bitirmek için boş Enter):
Günün yıldızı: Türk kahvesi
```

## Sınıflar

```
kafe/
  models.py         MenuItem, Customer, OrderStatus (Enum), OrderLine, Order
                    sipariş toplamı → K3, sipariş durumu → K5
  payments.py       PaymentMethod (soyut) → CashPayment (hazır örnek)
                                          → CardPayment (K1), StudentCardPayment (K2)
  receipt.py        Receipt; yazdırılan fiş → K6
  repositories.py   MenuRepository (soyut) → InMemoryMenuRepository (hazır)
                                           → JsonMenuRepository (K4)
  cafe.py           Cafe: sipariş açar, ürün ekler, ödemeyi alır; günün yıldızı → K7 ⭐
  errors.py         CafeError ve ondan türeyen hata sınıfları (hazır)
main.py             konsol menüsü; yalnızca sınıfları kullanır
data/menu.json      kafenin menüsü
```

## Kurallar

- Kurallar (toplam, indirim, durum sırası) sınıfların içinde durur. `main.py` yalnızca sınıfları kullanır ve ekrana yazar.
- Kural bozulunca `CafeError`'dan türeyen bir hata fırlatın; `main.py` hepsini yakalayıp mesajı gösterir.
- Dosya okurken `encoding="utf-8"` yazın; yoksa "Poğaça" bozulur.
- Kod İngilizce (sınıf, metot ve değişken adları), açıklamalar ve commit mesajları Türkçe.
