trade_count = 125
gross_amount = 10_250.75
currency = "INR"
is_valid = gross_amount > 0
rejection_reason = None

amounts = [1250.0, -25.0, 480.5, 0.0]
valid_total = 0.0
invalid_count = 0
for amount in amounts:
    if amount > 0:
        valid_total += amount
    else:
        invalid_count += 1

# Adding separate 0 count and negative count
zero_count = 0
negative_count = 0
for amount in amounts:
    if amount == 0:
        zero_count += 1
    elif amount < 0:
        negative_count += 1


print(f"{trade_count} trades | {currency} {gross_amount:,.2f}")
print("gross amount:", gross_amount)
print("valid total:", valid_total)
print("invalid count:", invalid_count)
print("zero count:", zero_count)
print("negative count:", negative_count)


statuses = ["NEW", "CANCELLED", "REJECTED", "AMENDED", "FILLED"]
for status in statuses:
    if status in ["NEW", "AMENDED"]:
        print(status,"--> ACCEPTED")
    else:
        print(status,"--> REJECTED")

values = [0, "", [], None]
for value in values:
    print(repr(value), "-> bool:", bool(value))

for value in values:
    if value is None:
        print("None: No value was supplied")
    elif isinstance(value, str) and value == "":
        print("Empty string: text was supplied but it is empty")
    elif isinstance(value, list) and len(value) == 0:
        print("Empty list: a list was supplied but it is empty")
    elif isinstance(value, int) and value == 0:
        print("Zero: valid number which is zero")