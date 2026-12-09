class Basket:
    def __init__(self, total):
        self.total = total
        self._discount = 0          # Internal state — no getter or setter

    def apply_coupon(self, code):
        if code == "SAVE20":
            self._discount = 20     # Used internally by the class

    def final_price(self):
        return self.total * (1 - self._discount / 100)

b1 = Basket(1000)
b1.apply_coupon("SAVE20")
print(b1.final_price())             # 800.0 — caller never touches _discount
print(b1._discount)