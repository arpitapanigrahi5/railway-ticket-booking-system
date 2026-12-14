"""Static train, class, and promotional configuration."""

TRAIN_TYPES = {
    "1": {"name": "Superfast", "speed": 120, "premium": 1.50, "surcharge": 100},
    "2": {"name": "Express", "speed": 110, "premium": 1.25, "surcharge": 50},
    "3": {"name": "Fast Passenger", "speed": 90, "premium": 1.00, "surcharge": 0},
}

TRAVEL_CLASSES = {
    "1": {"name": "Sleeper", "multiplier": 1.0, "free_baggage": 20},
    "2": {"name": "AC 3-Tier", "multiplier": 1.5, "free_baggage": 30},
    "3": {"name": "AC 2-Tier", "multiplier": 2.0, "free_baggage": 40},
}

PROMO_CODES = {
    "ADG20": {"kind": "percentage", "value": 20},
    "WINTER500": {"kind": "flat", "value": 500},
}

BASE_FARE = 100
SENIOR_AGE_LIMIT = 60
SENIOR_DISCOUNT = 0.40
EXCESS_BAGGAGE_RATE = 15
