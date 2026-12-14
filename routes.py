"""Route data and route lookup helpers."""

ROUTES = {
    ("New Delhi", "Mumbai"): 1460,
    ("New Delhi", "Kolkata"): 1525,
    ("New Delhi", "Chennai"): 2200,
    ("New Delhi", "Hyderabad"): 1670,
    ("Mumbai", "Kolkata"): 1970,
    ("Mumbai", "Chennai"): 1300,
    ("Mumbai", "Hyderabad"): 711,
    ("Kolkata", "Chennai"): 1200,
    ("Kolkata", "Hyderabad"): 1600,
    ("Chennai", "Hyderabad"): 633,
}

def get_cities():
    """Return the unique cities in a stable, display-friendly order."""
    return sorted({city for pair in ROUTES for city in pair})

def get_distance(origin, destination):
    """Return distance for either direction, or None when route is unavailable."""
    if origin == destination:
        return None
    return ROUTES.get((origin, destination), ROUTES.get((destination, origin)))

def get_available_routes():
    """Return each route once, with its distance."""
    return [(origin, destination, distance)
            for (origin, destination), distance in ROUTES.items()]
