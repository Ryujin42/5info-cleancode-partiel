from abc import abstractmethod

from ..event import Event
from .notificationObserver import NotificationObserver


class EventManager:
    @abstractmethod 
    def subscribe(self, event: Event, observer: NotificationObserver) -> None:
        pass

    @abstractmethod
    def unsubscribe(self, event: Event, observer: NotificationObserver) -> None:
        pass

    @abstractmethod
    def notify(self, event: Event, data: dict) -> None:
        pass
