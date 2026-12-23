class ReceiptService:
    def __init__(self, store, quotes):
        self.store = store
        self.quotes = quotes

    def receipt(self, number):
        item = self.store.get(number)
        amount = (
            item.amount
            if item.amount is not None
            else self.quotes.quote(item.zone, item.weight, item.service)
        )
        return {"number": number, "service": item.service, "amount": amount}

class DispatchService:
    def lane(self, booking):
        return "priority" if booking.service == "express" else "regular"