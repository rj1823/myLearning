"""Practice examples for lists, tuples, dictionaries, and sets."""


def duplicate_ids_and_totals_by_desk(trades):
    """Return duplicate trade IDs and the total amount for each desk."""
    seen_ids = set()
    duplicate_ids = set()
    totals_by_desk = {}

    for trade in trades:
        trade_id = trade["trade_id"]
        desk = trade["desk"]
        amount = trade["amount"]

        if trade_id in seen_ids:
            duplicate_ids.add(trade_id)
        seen_ids.add(trade_id)
        totals_by_desk[desk] = totals_by_desk.get(desk, 0.0) + amount

    return duplicate_ids, totals_by_desk


def currency_summary(trades):
    """Return currencies, totals of positive amounts, and invalid trade IDs.

    An amount is invalid when it is missing, ``None``, zero, or negative.
    ``dict.get`` lets the code handle records without an ``amount`` key.
    """
    currencies = set()
    totals_by_currency = {}
    invalid_amount_trade_ids = []

    for trade in trades:
        currency = trade["currency"]
        amount = trade.get("amount")
        currencies.add(currency)

        if amount is None or amount <= 0.0:
            invalid_amount_trade_ids.append(trade["trade_id"])
            continue

        totals_by_currency[currency] = (
            totals_by_currency.get(currency, 0.0) + amount
        )

    return currencies, totals_by_currency, invalid_amount_trade_ids


trades = [
    {"trade_id": "T101", "desk": "FX", "amount": 1200.0},
    {"trade_id": "T102", "desk": "EQ", "amount": 800.0},
    {"trade_id": "T101", "desk": "FX", "amount": 1200.0},
]

currency_trades = [
    {"trade_id": "T001", "currency": "INR", "amount": 1250.0},
    {"trade_id": "T002", "currency": "USD", "amount": 800.0},
    {"trade_id": "T003", "currency": "INR", "amount": -25.0},
    {"trade_id": "T004", "currency": "GBP", "amount": None},
    {"trade_id": "T005", "currency": "USD", "amount": 1000.5},
    {"trade_id": "T006", "currency": "INR", "amount": 480.5},
    {"trade_id": "T007", "currency": "EUR", "amount": 0.0},
    {"trade_id": "T008", "currency": "USD"},
    {"trade_id": "T009", "currency": "INR", "amount": 269.5},
]

if __name__ == "__main__":
    duplicate_ids, totals_by_desk = (
        duplicate_ids_and_totals_by_desk(trades)
    )

    currencies, totals_by_currency, invalid_amount_trade_ids = (
        currency_summary(currency_trades)
    )

    print("Duplicate trade IDs:", sorted(duplicate_ids))
    print("Totals by desk:", totals_by_desk)
    print("Unique currencies:", sorted(currencies))
    print("Positive totals by currency:", totals_by_currency)
    print("Invalid amount trade IDs:", invalid_amount_trade_ids)

    supported_currencies = {"INR", "USD", "GBP"}
    currencies_to_check = ["INR", "EUR", "JPY"]

    for currency in currencies_to_check:
        if currency in supported_currencies:
            print(currency, "-> SUPPORTED")
        else:
            print(currency, "-> NOT SUPPORTED")

# A set is preferable for repeated membership checks because it stores unique
# values and has O(1) average lookup time; a list lookup takes O(n) time.
