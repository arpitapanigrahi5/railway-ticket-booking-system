# Railway Ticket Booking System

A modular, interactive Python command-line application for calculating railway
ticket fares, checking passenger baggage, and applying one promotional code.

## Requirements

- Python 3.8 or later
- No third-party packages are required.

## Project structure

```text
railway_ticket_booking/
├── main.py          # Command-line flow and booking summary
├── routes.py        # Available route and distance data
├── config.py        # Train, class, fare constants, and promo configuration
├── fare.py          # Fare, subtotal, travel-time, and promo calculations
├── input_utils.py   # Reusable input validation helpers
└── README.md        # Setup and usage instructions
```

## Run the application

1. Extract the ZIP archive.
2. Open a terminal in the extracted `railway_ticket_booking` folder.
3. Run:

   ```bash
   python3 main.py
   ```

   On Windows, `python main.py` may be used instead.

## How to use

1. Choose an origin and a valid destination from the displayed cities.
2. Select a train type and travel class.
3. Enter the number of passengers.
4. For each passenger, enter their name, age, and baggage weight in kg.
   Enter `0` when the passenger has no baggage.
5. Review the individual fare breakdown.
6. Enter `ADG20`, `WINTER500`, or press Enter to skip the promo code.
7. Review the final booking summary.

## Fare calculation order

For each passenger, the application applies the required steps in order:

1. INR 100 base fare plus progressive distance slabs.
2. 40% senior citizen discount only when age is strictly greater than 60.
3. Selected train premium.
4. Selected class multiplier.
5. INR 15 per kg for baggage above the class allowance.
6. Train-type flat surcharge.

The passenger totals are added to form the subtotal. `ADG20` deducts 20%;
`WINTER500` deducts INR 500, capped at the subtotal so the final amount
cannot be negative. Only one promo code is accepted per booking.

## Input handling and design

- Numeric inputs are validated and invalid entries are reprompted.
- Menu choices are checked against the available options.
- Negative baggage weights are rejected; zero is accepted to represent no baggage.
- The origin and destination must be different and connected by a listed route.
- Fare logic and static configuration are separated from the command-line driver.
- `fare.py` contains calculation functions without user input or output.
