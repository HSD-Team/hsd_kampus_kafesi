"""Ödeme sonunda verilen fiş."""

from dataclasses import dataclass


@dataclass
class Receipt:
    """Ödeme fişi. Her ödeme yöntemi pay() sonunda bir Receipt döndürür."""

    method: str
    amount: float
    change: float = 0.0
    note: str = ""

    def __str__(self) -> str:
        """Fişi yazdırılabilir metin olarak döndürür: print(fis) bunu kullanır."""
        # TODO(K6) · Kolay: Fiş
        # Ne yapacaksınız: Şu an print(fis), dataclass'ın hazır gösterimini yazıyor:
        #   Receipt(method='Nakit', amount=50.0, change=0.0, note='')
        # Bunun yerine okunur bir fiş döndürün.
        # Adımlar: Satırları bir listede toplayıp "\n".join(satirlar) döndürün:
        #   1) "--- Kampüs Kafesi ---"
        #   2) f"Ödeme: {self.method}"
        #   3) f"Tutar: {self.amount:.2f} TL"
        #   4) Yalnızca para üstü 0'dan büyükse: f"Para üstü: {self.change:.2f} TL"
        #   5) Yalnızca not boş değilse: f"Not: {self.note}"
        # Bitti mi?: tests/test_receipt.py → test_receipt_str skip'siz geçer.
        return repr(self)
