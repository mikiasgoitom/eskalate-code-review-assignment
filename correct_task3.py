def average_valid_measurements(values: list) -> float:
    total = 0.0
    count = 0

    for v in values:
        # try to convert v to float, if v is not int, float or str representing a number, skip it
        try:
            val = float(v) # float() changes int, float or str (e.g., 5, 75.5 or "105.5") to float
            total += val
            count += 1
        except (TypeError, ValueError):
            continue
    
    # prevent division by zero
    if count == 0:
        return 0.0
    
    return total / count
