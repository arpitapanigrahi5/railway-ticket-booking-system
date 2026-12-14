"""Pure fare calculations. No input() or print() calls belong in this module."""

from config import (
    BASE_FARE, SENIOR_AGE_LIMIT, SENIOR_DISCOUNT,
    EXCESS_BAGGAGE_RATE, PROMO_CODES,
)

def calculate_slab_fare(distance_km):
    """Base fare plus progressive distance slabs."""
    if distance_km <= 0:
        raise ValueError("Distance must be greater than zero.")

    first_slab = min(distance_km, 100) * 1.00
    second_slab = min(max(distance_km - 100, 0), 200) * 0.80
    third_slab = max(distance_km - 300, 0) * 0.60
    return round(BASE_FARE + first_slab + second_slab + third_slab, 2)

def calculate_passenger_fare(distance_km, age, baggage_kg, train, travel_class):
    """Apply the six required fare steps in the specified order."""
    step_1 = calculate_slab_fare(distance_km)

    step_2 = step_1 * (1 - SENIOR_DISCOUNT) if age > SENIOR_AGE_LIMIT else step_1
    step_3 = step_2 * train["premium"]
    step_4 = step_3 * travel_class["multiplier"]

    excess_kg = max(0.0, baggage_kg - travel_class["free_baggage"])
    step_5 = excess_kg * EXCESS_BAGGAGE_RATE
    step_6 = train["surcharge"]

    final_fare = round(step_4 + step_5 + step_6, 2)

    return {
        "slab_fare": round(step_1, 2),
        "senior_discount_applied": age > SENIOR_AGE_LIMIT,
        "after_senior_discount": round(step_2, 2),
        "after_train_premium": round(step_3, 2),
        "after_class_premium": round(step_4, 2),
        "free_baggage_kg": travel_class["free_baggage"],
        "excess_baggage_kg": round(excess_kg, 2),
        "baggage_fee": round(step_5, 2),
        "train_surcharge": round(step_6, 2),
        "total": final_fare,
    }

def calculate_subtotal(passengers):
    """Add the final individual passenger fares."""
    return round(sum(item["fare_details"]["total"] for item in passengers), 2)

def calculate_travel_time(distance_km, speed_kmph):
    """Return journey duration as (whole_hours, remaining_minutes)."""
    total_minutes = round((distance_km / speed_kmph) * 60)
    return divmod(total_minutes, 60)

def apply_promo(subtotal, promo_code):
    """Return (discount, final_total, message). Invalid/blank codes give no discount."""
    code = promo_code.strip().upper()
    if not code:
        return 0.0, round(subtotal, 2), "No promo code applied."

    promo = PROMO_CODES.get(code)
    if promo is None:
        return 0.0, round(subtotal, 2), "Invalid promo code. No discount applied."

    if promo["kind"] == "percentage":
        discount = subtotal * promo["value"] / 100
    else:
        discount = min(float(promo["value"]), subtotal)

    discount = round(discount, 2)
    return discount, round(max(0.0, subtotal - discount), 2), f"Promo code {code} applied."
