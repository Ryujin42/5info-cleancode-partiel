from .interfaces.eventManager import EventManager
from .interfaces.notificationObserver import NotificationObserver
from .event import Event


class NotificationManager(EventManager):
    def __init__(self) -> None:
        self.__observers: dict[Event, list[NotificationObserver]] = {}

    def subscribe(self, event: Event, observer: NotificationObserver) -> None:
        if event not in self.__observers:
            self.__observers[event] = []
        self.__observers[event].append(observer)

    def unsubscribe(self, event: Event, observer: NotificationObserver) -> None:
        self.__observers[event].remove(observer)

    def notify(self, event: Event, data: dict) -> None:
        for observer in self.__observers.get(event, []):
            observer.notify(event, data)
