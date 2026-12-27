# Implements airline lookup functions

from data import (
    FLIGHTS,
    AIRCRAFT,
    PASSENGERS,
    MAINTENANCE,
    GATES,
    WEATHER
)

def get_flight_status(flight_number):
    flight = FLIGHTS.get(flight_number.upper())

    if flight is None:
        return {
            "status" : "not_found",
            "message": f"Flight with number {flight_number} is not found in our records"
        }

    return {
        "flight_number": flight_number.upper(),
        **flight
    }

def search_passenger(name):
    for passenger_name, passenger_details in PASSENGERS.items():
        if passenger_name.lower() == name.strip().lower():
            return {
                "passenger_name": passenger_name,
                **passenger_details
            }

    return {
        "status": "not_found",
        "message" : f"Passenger with name {name} is not found in our records"
    }

def maintenance_history(tail_number):
    maintenance_history = MAINTENANCE.get(tail_number.upper())

    if maintenance_history is None:
        return {
            "status": "not_found",
            "message" : f"Maintenance history for tail number {tail_number} is not found in our records"
        }

    return {
        "tail_number":tail_number,
        **maintenance_history
    }

def find_available_gate(terminal):
    for gate_number, gate_details in GATES.items():
        if (gate_details["terminal"] == terminal.upper() and gate_details["available"]):
            return {
                "gate": gate_number,
                **gate_details
            }

    return {
        "status": "not_found",
        "message" : f"There is no gate available in terminal {terminal}"
    }

def get_weather(airport):
    try:
        # Simulate weather service failure
        if airport.upper() == "BLR":
            raise ConnectionError("Weather service unavailable")

        weather = WEATHER.get(airport.upper())

        if weather is None:
            return {
                "status": "not_found",
                "message": f"Weather details for airport {airport} is not found in our records"
            }

        return {
            "airport": airport,
            **weather
        }

    except ConnectionError as e:
        return {
            "status": "error",
            "message": str(e)
        }
    
def lookup_aircraft(aircraft_type):
    aircraft = AIRCRAFT.get(aircraft_type.upper())

    if aircraft is None:
        return {
            "status": "not_found",
            "message": f"Aircraft details not found in our records for {aircraft_type}"
        }

    return {
        "aircraft_type":aircraft_type,
        **aircraft
    }