# Tests tools independently

from pprint import pprint

from tools import (
    get_flight_status,
    search_passenger,
    maintenance_history,
    find_available_gate,
    get_weather,
    lookup_aircraft
)


def test_tools():
    print("\n--- Flight Status ---")
    print("\n--- Positive Scenario ----")
    pprint(get_flight_status("AI203"))

    print("\n--- Negative Scenario ----")
    pprint(get_flight_status("AI209"))

    print('-' * 120)

    print("\n--- Passenger Search ---")
    print("\n--- Positive Scenario ----")
    pprint(search_passenger("Aarav Shah"))

    print("\n--- Negative Scenario ----")
    pprint(search_passenger("Dimple Shah"))

    print('-' * 120)

    print("\n--- Maintenance History ---")
    print("\n--- Positive Scenario ----")
    pprint(maintenance_history("VT-ABC"))

    print("\n--- Negative Scenario ----")
    pprint(maintenance_history("VT-ABCD"))

    print('-' * 120)
    
    print("\n--- Available Gate ---")
    print("\n--- Positive Scenario ----")
    pprint(find_available_gate("T3"))

    print("\n--- Negative Scenario ----")
    pprint(find_available_gate("T5"))

    print('-' * 120)

    print("\n--- Weather ---")
    print("\n--- Positive Scenario ----")
    pprint(get_weather("DEL"))

    print("\n--- Negative Scenario ---")
    pprint(get_weather("BLR"))

    print('-' * 120)

    print("\n--- Aircraft Lookup ---")
    print("\n--- Positive Scenario ----")
    pprint(lookup_aircraft("A320"))

    print("\n--- Negative Scenario ---")
    pprint(lookup_aircraft("A321"))

    print('-' * 120)

    print("\n--- Positive Scenario ----")
    pprint(get_flight_status("AI305"))

    print("\n--- Negative Scenario ---")
    pprint(get_flight_status("AI999"))


if __name__ == "__main__":
    test_tools()