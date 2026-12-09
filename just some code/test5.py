class Employee:
    def __init__(self, name: str, baseSalary: float) -> None:
        self.name = name
        self.baseSalary = baseSalary
    
    @property
    def name(self) -> str:
        return self._name
    @name.setter
    def name(self, na: str) -> None:
        if not isinstance(na, str):
            raise TypeError("Name must be a string!")
        elif not na.strip():
            raise ValueError("Name cant be empty!")
        self._name = na
        
    @property
    def baseSalary(self) -> float:
        return self._baseSalary
    @baseSalary.setter
    def baseSalary(self, salary: float) -> None:
        if salary < 0:
            raise ValueError("Salary must be +ve!")
        self._baseSalary = salary
    
    def calculatePay(self) -> float:
        return self._baseSalary
    
class FulltimeEmployee(Employee):
    def __init__(self, name: str, baseSalary: float, bonus: float)-> None:
        super().__init__(name, baseSalary)   
        self.bonus = bonus
    
    @property
    def bonus(self) -> float:
        return self._bonus
    @bonus.setter
    def bonus(self, amt:float) -> None:
        if amt < 0:
            raise ValueError("Bonus should not be -ve!")
        self._bonus = amt
    
    def calculatePay(self) -> float:
        return super().calculatePay() + self._bonus

class ContractEmployee(Employee):
    def __init__(self, name: str, hourlyRate: float, hoursWorked: float) -> None:
        super().__init__(name, 0.0)
        self.hourlyRate = hourlyRate
        self.hoursWorked = hoursWorked
    
    @property
    def hourlyRate(self) -> float:
        return self._hourlyRate
    @hourlyRate.setter
    def hourlyRate(self, amt: float) -> None:
        if amt < 0:
            raise ValueError("Hourly Rate mustnot be -ve!")
        self._hourlyRate = amt
        
    @property
    def hoursWorked(self) -> float:
        return self._hoursWorked
    @hoursWorked.setter
    def hoursWorked(self, amt: float) -> None:
        if amt < 0:
            raise ValueError("Hours Worked must not be -ve!")
        self._hoursWorked = amt
    
    def calculatePay(self) -> float:
        return self._hourlyRate * self._hoursWorked