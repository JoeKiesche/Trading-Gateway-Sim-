from models.order import Order

def validate_order(message: str) -> Order:
    parts = message.split()
    length = len(parts)
    if length != 4:
        raise ValueError(f"Invalid order format. Expected 4 parts, got {length}.")
    
    #Setting values to each part of the order
    side = parts[0]
    symbol = parts[1]

    #Try catch to validate if int
    try: 
        quantity = int(parts[2])

    except ValueError:
        raise ValueError("Invalid order format. Please ensure quantity is an integer.")
    
    # Try catch to validate if float
    try: 
        price = float(parts[3])

    except ValueError:
        raise ValueError("Invalid order format. Please ensure price is a float.")

    
    return Order(SIDE=side, SYMBOL=symbol, QUANTITY=quantity, PRICE=price)

#TEST CASES

print(validate_order("BUY AAPL 10 150.00"))
print("\n")
