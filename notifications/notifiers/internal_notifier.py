from ..interfaces.notificationObserver import NotificationObserver
from ..event import Event

class InternalNotifier(NotificationObserver):
    def __init__(self, recipient: str) -> None:
        self.__recipient = recipient

    def notify(self, event: Event, data: dict) -> None:
        print(f"[INTERNAL {self.__recipient}] {event}: {data}")
