class Account:
    def __init__(self, bal):
        print("1. Inside __init__, bal =", bal)
        self.bal = bal  # Triggers setter with (self, 500)

    @property
    def bal(self):
        return self._bal

    @bal.setter
    def bal(self, val):
        print("2. Inside @bal.setter, val =", val)
        if val < 0:
            raise ValueError("Balance cannot be negative")
        self._bal = val


a = Account(500)
print(getattr(a,"bal","nope"))
print(getattr(a,"_bal","nope2"))
print(getattr(a,"val","nope3"))
# Output:
# 1. Inside __init__, bal = 500
# 2. Inside @bal.setter, val = 500