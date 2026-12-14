from abc import ABC, abstractmethod


class PowerUp(ABC):
    @abstractmethod
    def activate(self, player: str) -> None:
        pass


class SpeedBoost(PowerUp):
    def activate(self, player: str) -> str:
        print ("Speed Boost Activated!")


class HealthPack(PowerUp):
    def activate(self, player: str) -> str:
        print ("Health Pack Activated!")


class BrokenBoost(PowerUp):
    def use(self, player: str) -> str:
        print ("Speed Boost Activated!")


s = SpeedBoost()
h = HealthPack()
b = BrokenBoost()

s.activate("Jaadu")
h.activate("Jaadu2")
b.activate("Jaadu3")
