class BankAccount:
    bank_name = "PyBank"
    
    def __init__(self,owner: str) -> None:
        self.owner = owner
        
class SavingsAccount(BankAccount):
    def __init__(self, owner: str, balance: float) -> None:
        super().__init__(owner)
        self.balance = balance
    
    @property
    def balance(self) -> float:
        return self._balance
    
    @balance.setter
    def balance(self, bal: float) -> None:
        if bal < 0:
            raise ValueError("Balance cant be -ve!")
        self._balance = bal
        
    @balance.deleter
    def balance(self) -> None:
        self._balance = 0
        
    @property 
    def tier(self) -> str:
        if self._balance >= 10000:
            return "Gold"
        else:
            return "Standard"
    
    def _set_pin(self,val: int) -> None:
        self._pin = val
        
    pin = property(fset=_set_pin)
    
acc = SavingsAccount("Aarav", 10000)
acc.pin = 4321

print(acc.bank_name, acc.owner, acc.balance, acc.tier)  # PyBank Aarav 10000 Gold
print(vars(acc))                                        # {'owner': 'Aarav', '_balance': 10000, '_pin': 4321}

del acc.balance
print(acc.balance, acc.tier)                            # 0 Standard