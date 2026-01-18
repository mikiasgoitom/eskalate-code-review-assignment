def calculate_average_order_value(orders: list[dict]) -> float:
    # check if orders is empty
    if not orders:
        return 0.0
    
    total = 0
    valid_count = 0

    for order in orders:
        # use .get() to avoid KeyError
        if order.get("status") != "cancelled":
            amount = order.get("amount", 0)
            
            # ensure that amount is a number to avoid TypeError
            if isinstance(amount, (int, float)):
                total += amount
                valid_count += 1
    
    # this prevents division by zero           
    if valid_count == 0:
        return 0.0

    return total / valid_count

