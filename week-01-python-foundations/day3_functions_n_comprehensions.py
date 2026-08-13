# Function to check if a currency is valid based on allowed currencies
def is_valid_currency(currency, allowed):
    if currency in allowed:
        return True
    else:
        return False

def summarize_amounts(amounts):
    """
    Summarizes the given list of amounts.

    Returns a dictionary with the total, count, maximum, and minimum of the amounts.
    """
    if not amounts:
        return {
            "total": 0.0,
            "count": 0,
            "max": None,
            "min": None
        }

    total = sum(amounts)
    count = len(amounts)
    max_amount = max(amounts)
    min_amount = min(amounts)

    return {
        "total": total,
        "count": count,
        "max": max_amount,
        "min": min_amount
    }


if __name__ == "__main__":
    allowed_currencies = {"INR", "USD", "GBP"}
    print(is_valid_currency("INR", allowed_currencies))  # True
    print(is_valid_currency("EUR", allowed_currencies))  # False
    print(is_valid_currency("USD", allowed_currencies))  # True
    print(is_valid_currency("inr", allowed_currencies))  # False (case-sensitive check)

    amounts = [1250.0, 800.0, 1000.5, 480.5, 269.5]
    summary = summarize_amounts(amounts)
    print(summary)

    print(summarize_amounts([]))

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

    threshold = 500.0

    high_value_trade_ids = [
        trade["trade_id"] for trade in currency_trades if trade.get("amount") is not None and trade.get("amount", 0) > threshold
    ]

    print("High value trade IDs:", high_value_trade_ids)

    currencies = {
        trade["currency"] for trade in currency_trades if trade.get("currency") is not None
    }
    print("Unique currencies:", (currencies))

    currency_by_trade_id = {
        trade["trade_id"]: trade["currency"] for trade in currency_trades if trade.get("amount") is not None
    }
    print("Currencies by trade ID:", currency_by_trade_id)



    '''
    What each function receives.
        Function receives input parameters and processes them to produce output.
    What each function returns.
        Function returns a value that can be used by other parts of the program.
    Why it returns values instead of printing internally.
        Returning values allows for more flexible and reusable code.
    Why the functions are easier to test than one large script.
        Each function can be tested independently with specific inputs and expected outputs.
    '''