"""Interactive command-line driver for the Railway Ticket Booking System."""

from routes import get_cities, get_distance, get_available_routes
from config import TRAIN_TYPES, TRAVEL_CLASSES
from fare import (
    calculate_passenger_fare, calculate_subtotal,
    calculate_travel_time, apply_promo,
)
from input_utils import read_non_empty, read_int, read_float, choose_from_menu

def display_routes():
    print("\\nAVAILABLE ROUTES")
    print("-" * 54)
    for origin, destination, distance in get_available_routes():
        print(f"{origin} <-> {destination}: {distance:,} km")

def collect_journey():
    cities = get_cities()
    city_options = {str(index + 1): city for index, city in enumerate(cities)}

    display_routes()
    print("\\nSelect your origin:")
    origin_choice = choose_from_menu("ORIGIN", city_options)
    origin = city_options[origin_choice]

    destination_options = {
        str(index + 1): city for index, city in enumerate(cities) if city != origin
    }
    destination = None
    while destination is None:
        print("\\nSelect your destination:")
        destination_choice = choose_from_menu("DESTINATION", destination_options)
        candidate = destination_options[destination_choice]
        if get_distance(origin, candidate) is None:
            print("That route is not available. Please choose another destination.")
        else:
            destination = candidate

    return origin, destination, get_distance(origin, destination)

def collect_passengers(distance, train, travel_class):
    passenger_count = read_int("\\nNumber of passengers: ", minimum=1)
    passengers = []

    for number in range(1, passenger_count + 1):
        print(f"\\nPASSENGER {number}")
        name = read_non_empty("Passenger name: ")
        age = read_int("Age in years: ", minimum=0)
        baggage = read_float("Baggage weight in kg (0 if none): ", minimum=0)

        fare_details = calculate_passenger_fare(
            distance, age, baggage, train, travel_class
        )
        passengers.append({"name": name, "age": age, "baggage": baggage,
                           "fare_details": fare_details})
    return passengers

def display_passenger_breakdown(passengers):
    print("\\nINDIVIDUAL FARE BREAKDOWN")
    print("=" * 68)
    for index, passenger in enumerate(passengers, start=1):
        details = passenger["fare_details"]
        print(f"{index}. {passenger['name']} (Age: {passenger['age']})")
        print(f"   Slab fare:                 INR {details['slab_fare']:.2f}")
        if details["senior_discount_applied"]:
            print("   Senior citizen discount:   40%")
        else:
            print("   Senior citizen discount:   Not applicable")
        print(f"   After train premium:       INR {details['after_train_premium']:.2f}")
        print(f"   After class premium:       INR {details['after_class_premium']:.2f}")
        print(f"   Free baggage allowance:    {details['free_baggage_kg']} kg")
        print(f"   Excess baggage:            {details['excess_baggage_kg']:.2f} kg")
        print(f"   Excess baggage fee:        INR {details['baggage_fee']:.2f}")
        print(f"   Train surcharge:           INR {details['train_surcharge']:.2f}")
        print(f"   Passenger total:           INR {details['total']:.2f}")
        print("-" * 68)

def display_booking_summary(origin, destination, distance, train, travel_class,
                            passengers, subtotal, promo_message, discount, total):
    print("\\n" + "=" * 68)
    print("                    RAILWAY BOOKING SUMMARY")
    print("=" * 68)
    print(f"Journey:       {origin} -> {destination}")
    print(f"Distance:      {distance:,} km")
    print(f"Train:         {train['name']} ({train['speed']} km/hr)")
    print(f"Class:         {travel_class['name']}")
    hours, minutes = calculate_travel_time(distance, train["speed"])
    print(f"Travel time:   approximately {hours} hour(s) {minutes} minute(s)")
    print(f"Passengers:    {len(passengers)}")
    print("-" * 68)
    print(f"Subtotal:      INR {subtotal:.2f}")
    print(promo_message)
    print(f"Promo discount: INR {discount:.2f}")
    print(f"FINAL TOTAL:   INR {total:.2f}")
    print("=" * 68)
    print("Thank you for booking with us!")

def run_booking():
    print("=" * 68)
    print("              INTERACTIVE RAILWAY TICKET BOOKING")
    print("=" * 68)

    origin, destination, distance = collect_journey()

    train_choice = choose_from_menu(
        "SELECT TRAIN TYPE",
        {key: f"{value['name']} — {value['speed']} km/hr"
         for key, value in TRAIN_TYPES.items()}
    )
    train = TRAIN_TYPES[train_choice]

    class_choice = choose_from_menu(
        "SELECT TRAVEL CLASS",
        {key: f"{value['name']} — {value['multiplier']}x fare, "
              f"{value['free_baggage']} kg free baggage"
         for key, value in TRAVEL_CLASSES.items()}
    )
    travel_class = TRAVEL_CLASSES[class_choice]

    passengers = collect_passengers(distance, train, travel_class)
    display_passenger_breakdown(passengers)

    subtotal = calculate_subtotal(passengers)
    print(f"\\nBooking subtotal: INR {subtotal:.2f}")
    promo_code = input("Enter promo code (press Enter to skip): ")
    discount, final_total, promo_message = apply_promo(subtotal, promo_code)

    display_booking_summary(
        origin, destination, distance, train, travel_class,
        passengers, subtotal, promo_message, discount, final_total
    )

def main():
    while True:
        try:
            run_booking()
        except (EOFError, KeyboardInterrupt):
            print("\\nInput cancelled. Exiting safely.")
            return
        except (ValueError, KeyError) as error:
            # Defensive last-resort handling; normal invalid inputs are reprompted.
            print(f"\\nBooking could not be completed: {error}")
        try:
            again = input("\\nWould you like to make another booking? (y/n): ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\\nExiting safely.")
            return
        if again not in ("y", "yes"):
            print("Goodbye!")
            return

if __name__ == "__main__":
    main()
