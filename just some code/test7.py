from abc import ABC, abstractmethod

class product:
    def __init__(self, name: str, price: float) ->None:
        self.name = name
        self.price = price
    
    @property
    def name(self) -> str:
        return self._name
    @name.setter
    def name(self, n: str) -> None:
        if not isinstance(n, str):
            raise TypeError("Name must be a string!")
        if not n.strip():
            raise ValueError("Name cant be empty!")
        self._name = n
    
    @property
    def price(self) -> float:
        return self._price
    @price.setter
    def price(self, val: float) -> None:
        if not isinstance(val, (int, float)):
            raise TypeError("Price must be a number!")
        elif val < 0:
            raise ValueError("Price must not be -ve!")
        self._price = val
        
class DiscountStrategy(ABC):
    @abstractmethod
    def applyDiscount(self, total: float) -> float:
        pass
    
    def PercentageDiscount(self,price: float, percentage: float) -> float:
        if percentage < 0 or percentage > 100:
            raise ValueError("Percentage should be between 0 to 100!")
        return price - (price * percentage) / 100
    
    def FlatDiscount(self,price: float, discount: float) -> float:
        if discount < 0:
            raise ValueError("Discount cant be -ve!")
        return max(0.0,price - discount)
    
class ShoppingCart:
    pass  # to be continued