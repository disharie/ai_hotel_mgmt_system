def calculate_price(room_type, booked, total):
    base_prices = {
        "Standard": 1000,
        "Deluxe": 2000,
        "Suite": 3000
    }

    occupancy_rate = booked / total if total != 0 else 0

    # Simple AI logic
    dynamic_price = base_prices[room_type] + (occupancy_rate * 1000)

    return int(dynamic_price)