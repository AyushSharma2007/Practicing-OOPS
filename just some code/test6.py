from abc import ABC, abstractmethod


class Notifier(ABC):

    @abstractmethod
    def send(self, message: str) -> None:
        pass


class EmailNotifier(Notifier):

    def __init__(self, email: str) -> None:
        self.email = email

    def send(self, message: str) -> None:
        print(f"Sending email to {self.email}: {message}")

class SMSNotifier(Notifier):
    def __init__(self, mob_num: str) -> None:
        self.mob_num = mob_num
    
    def send(self, message: str) -> None:
        print(f"Sending SMS to {self.mob_num}: {message}")
        
def broadcastAlert(notifiers: list[Notifier], message: str) -> None:
    for notifier in notifiers:
        notifier.send(message)
            
            
# test

channels: list[Notifier] = [
    EmailNotifier("ayush@example.com"),
    SMSNotifier("9876543210"),
]

broadcastAlert(channels, "Server is back online!")

# n = Notifier()