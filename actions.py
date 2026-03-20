from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.events import SlotSet

PRICE_PER_TICKET = 150

class ActionCalculateAmount(Action):
    def name(self) -> Text:
        return "action_calculate_amount"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        tickets = tracker.get_slot("tickets_count")
        tickets = int(tickets) if tickets else 1
        total = tickets * PRICE_PER_TICKET

        return [SlotSet("amount", total)]

class ActionProcessPayment(Action):
    def name(self) -> Text:
        return "action_process_payment"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        dispatcher.utter_message(
            text=f"""✅ Payment successful!
🎬 Movie: {tracker.get_slot('movie_name')}
⏰ Time: {tracker.get_slot('show_time')}
🎟 Tickets: {tracker.get_slot('tickets_count')}
💺 Seats: {tracker.get_slot('seat_no')}
💰 Amount: ₹{tracker.get_slot('amount')}"""
        )
        return []
