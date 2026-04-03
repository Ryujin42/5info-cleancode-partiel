from abc import ABC, abstractmethod
from ..event import Event


class NotificationObserver(ABC):
    @abstractmethod 
    def notify(self, event: Event, data: dict) -> None:
        pass
