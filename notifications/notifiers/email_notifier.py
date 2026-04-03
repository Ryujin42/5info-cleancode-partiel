from ..interfaces.notificationObserver import NotificationObserver
from ..event import Event

class EmailNotifier(NotificationObserver):
    def __init__(self, recipient: str) -> None:
        self.__recipient = recipient

    def notify(self, event: Event, data: dict) -> None:
        print(f"[EMAIL {self.__recipient}] {event}: {data}")
