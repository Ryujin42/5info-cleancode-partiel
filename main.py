from notifications.notificationManager import NotificationManager
from notifications.event import Event
from notifications.notifiers.email_notifier import EmailNotifier
from notifications.notifiers.sms_notifier import SmsNotifier
from notifications.notifiers.internal_notifier import InternalNotifier

manager = NotificationManager()
manager.subscribe(Event.ORDER_CREATED,    EmailNotifier("client@example.com"))
manager.subscribe(Event.PAYMENT_FAILED,   EmailNotifier("support@shopeasy.com"))
manager.subscribe(Event.PACKAGE_SHIPPED,  SmsNotifier("+33 6 00 00 00 00"))
manager.subscribe(Event.HIGH_VALUE_ORDER, InternalNotifier("logistique"))

manager.notify(Event.ORDER_CREATED,    {"order_id": "#1042", "customer": "Alice"})
manager.notify(Event.PAYMENT_FAILED,   {"order_id": "#1042", "reason": "Fonds insuffisants"})
manager.notify(Event.PACKAGE_SHIPPED,  {"order_id": "#1042", "tracking": "FR12345"})
manager.notify(Event.HIGH_VALUE_ORDER, {"order_id": "#1043", "amount": 1500})
