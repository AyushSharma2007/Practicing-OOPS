class BankAccount:
    def __init__(self, owner: str, balance: float) -> None:
        self.owner = owner
        if balance < 0:
            raise ValueError("Balance cant be -ve!")
        self._balance = balance
        
    @property
    def balance(self) -> float:
        return self._balance
        
    @property
    def owner(self) -> str:
        return self._owner
    
    @owner.setter
    def owner(self, o: str) -> None:
        if not isinstance(o,str):
            raise TypeError("Owner name must be a string!")
        if not o.strip():
            raise ValueError("Owner name cant be empty!")
        self._owner = o.strip()
    
    def deposit(self,amount: float) -> None:
        if amount <= 0:
            raise ValueError("Amount cant be -ve or 0!")
        self._balance += amount
    
    def withdraw(self, amount: float) ->None:
        if amount <= 0:
            raise ValueError("Amount cant be -ve or 0!")
        elif amount > self._balance:
            raise ValueError("Insufficient balance!")
        self._balance -= amount
    
    
# t = BankAccount("Ayush", 400)
# t.deposit(200)
# print(t.balance)
# t.withdraw(500)
# print(t.balance)
