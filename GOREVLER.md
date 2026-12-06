# Görevler — Kampüs Kafesi

Program çalışıyor ama bazı kurallar bilerek boş bırakıldı. Her boş parça bir görev.
Herkes bir görev alır; aynı görevi iki kişi almasın.

## 3 adımda başla

1. Projeyi çalıştırın ([README → Nasıl çalıştırılır?](README.md#nasıl-çalıştırılır-windows)) ve `pytest -q` ile testlerin geçtiğini görün.
2. Aşağıdaki tablodan bir görev seçin. Issues sekmesinde o görevin issue'su varsa kendinize atayın; yoksa başlığı görev kodu ve adı olan bir issue açın (ör. `K1: Kartla ödeme`).
3. Kodda görevin etiketini arayın (VS Code: `Ctrl+Shift+F` → `TODO(K1)`). Yorumdaki adımları izleyin.

Görevin testi hazırdır ama `@pytest.mark.skip` ile kapalıdır. Görevi bitirince o satırı silin; test geçiyorsa görev tamamdır.
Dosyada başka skip kalmadıysa en üstteki `import pytest` artık kullanılmaz; `ruff check .` bunu söyler (F401), o satırı da silin.

## Görev tablosu

| Kod | Zorluk | Görev | Dosya |
|---|---|---|---|
| K1 | Kolay | Kartla ödeme | `kafe/payments.py` |
| K2 | Orta | Öğrenci kartı: %10 indirim, yalnızca öğrenciye | `kafe/payments.py` |
| K3 | Kolay | Sipariş toplamı (`@property`) | `kafe/models.py` |
| K4 | Orta | Menüyü `data/menu.json`'dan okumak | `kafe/repositories.py` |
| K5 | Orta | Sipariş durumu: Alındı → Hazırlanıyor → Hazır | `kafe/models.py` |
| K6 | Kolay | Okunur fiş (`__str__`) | `kafe/receipt.py` |
| K7 | ⭐ Ekstra | Günün yıldızı: en çok satan ürün | `kafe/cafe.py` |

## Görev kartları

### K1 · Kartla ödeme
- **Ne?** Tutarın tamamını karttan çeken ödeme yöntemi. Para üstü yoktur.
- **Nerede?** `kafe/payments.py` → `TODO(K1)`
- **Bitti mi?** `test_card_payment` skip'siz geçer; programda "2) Kart" seçilince fiş çıkar.
- **İpucu:** Hazır `CashPayment` sınıfına bakın; aynı kalıbın daha kısası.

### K2 · Öğrenci kartı
- **Ne?** Öğrencilere %10 indirim. Öğrenci olmayan biri bu yöntemi seçerse `NotAStudentError`.
- **Nerede?** `kafe/payments.py` → `TODO(K2)`
- **Bitti mi?** `test_student_card_*` testleri skip'siz geçer.
- **İpucu:** 65 TL'nin %10 indirimlisi `round(65 * 0.9, 2)` → 58.5. Hata sınıfı hazır: `raise NotAStudentError()`.

### K3 · Sipariş toplamı
- **Ne?** `order.total` siparişteki bütün satırların toplamını versin.
- **Nerede?** `kafe/models.py` → `TODO(K3)`
- **Bitti mi?** `test_order_total` skip'siz geçer; programda toplam yazılır.
- **İpucu:** Her satırın tutarı hazır: `line.subtotal`. `@property` sayesinde `order.total` parantezsiz okunur.

### K4 · Menü dosyası
- **Ne?** `JsonMenuRepository`, menüyü `data/menu.json` dosyasından okusun.
- **Nerede?** `kafe/repositories.py` → `TODO(K4)` (iki yer: `list_items` ve `get`)
- **Bitti mi?** `test_json_repository_*` testleri skip'siz geçer; program açılırken "yedek menü" uyarısı kaybolur ve 10 ürün listelenir.
- **İpucu:** `json.load(file)` bir sözlük listesi verir. `MenuItem(**row)`, sözlüğün anahtarlarını aynı adlı alanlara yerleştirir.

### K5 · Sipariş durumu
- **Ne?** `advance_status()` siparişi bir sonraki duruma geçirsin. Hazır olan sipariş ilerletilmek istenirse `InvalidStatusChangeError`.
- **Nerede?** `kafe/models.py` → `TODO(K5)`
- **Bitti mi?** `test_advance_status_*` testleri skip'siz geçer; programda "Alındı → Hazırlanıyor → Hazır" yazar.
- **İpucu:** `list(OrderStatus)` durumları sırayla verir. `.index(self.status) + 1` sıradakinin yeridir.

### K6 · Okunur fiş
- **Ne?** `print(fis)` dataclass'ın düz gösterimi yerine kafe fişi yazsın.
- **Nerede?** `kafe/receipt.py` → `TODO(K6)`
- **Bitti mi?** `test_receipt_str` skip'siz geçer.
- **İpucu:** `__str__`, `print` ve `str()` çağrıldığında kullanılan özel metottur. Satırları bir listeye ekleyip `"\n".join(...)` döndürün.

### K7 ⭐ · Günün yıldızı
- **Ne?** Gün boyunca en çok satılan ürünün adını bulun (adetlere göre).
- **Nerede?** `kafe/cafe.py` → `TODO(K7)`
- **Bitti mi?** `test_best_seller` skip'siz geçer; program kapanırken "Günün yıldızı" yazar.
- **İpucu:** 3. haftada sözlükle sayma yaptık: `counts[ad] = counts.get(ad, 0) + adet`.

## Birlikte: son adım

Bütün görevler merge edildikten sonra programı birlikte çalıştırın: Her biriniz bir müşteri olsun, biri öğrenci kartıyla, biri nakit, biri kartla ödesin. Son ekranı (fişler ve "Günün yıldızı") son PR'ın açıklamasına ekleyin.

## PR açarken

```powershell
git switch main
git pull
git switch -c feature/1-k1-kartla-odeme      # feature/<issue-no>-<kisa-ad>
```

Kodu yazıp testin skip satırını sildikten sonra:

```powershell
pytest -q
ruff check .
git add kafe tests
git commit -m "feat(K1): kartla ödeme"
git push -u origin feature/1-k1-kartla-odeme
```

- PR başlığı görev kodu ve adı olsun: `K1: Kartla ödeme`.
- Açıklamaya `Closes #<issue-no>` yazın; merge edilince issue kendiliğinden kapanır.
- Bir grup arkadaşınız onaylayınca **Squash and merge** ile birleştirin.
- PR'ınızda conflict çıkarsa: `git switch main`, `git pull`, `git switch -`, `git merge main`. Çözün, `pytest -q` çalıştırın, sonra commit ve push.
