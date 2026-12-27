# Stores mock airline operational data

FLIGHTS = {
    "AI203": {
        "status": "Scheduled",
        "departure_airport": "DEL",
        "arrival_airport": "BOM",
        "departure_time": "10:30",
        "gate": "B12",
        "terminal": "T3",
        "delay_minutes": 0,
        "tail_number": "VT-ABC"
    },
    "AI305": {
        "status": "Delayed",
        "departure_airport": "BOM",
        "arrival_airport": "BLR",
        "departure_time": "14:00",
        "gate": "A05",
        "terminal": "T2",
        "delay_minutes": 45,
        "tail_number": "VT-XYZ"
    },
    "AI305": {
            "status": "Delayed",
            "departure_airport": "BLR",
            "arrival_airport": "BOM",
            "departure_time": "00:00",
            "gate": "A07",
            "terminal": "T2",
            "delay_minutes": 45,
            "tail_number": "VT-XYZ"
    }
}

AIRCRAFT = {
    "A320": {
        "manufacturer": "Airbus",
        "capacity": 180,
        "length_m": 37.57,
        "wingspan_m": 35.8,
        "fuel_capacity_litres": 24210
    },
    "B737": {
        "manufacturer": "Boeing",
        "capacity": 189,
        "length_m": 39.52,
        "wingspan_m": 35.8,
        "fuel_capacity_litres": 26020
    }
}

PASSENGERS = {
    "Aarav Shah": {
        "booking_reference": "BK1001",
        "flight_number": "AI203",
        "seat": "12A",
        "destination": "BOM"
    },
    "Neha Mehta": {
        "booking_reference": "BK1002",
        "flight_number": "AI305",
        "seat": "15C",
        "destination": "BLR"
    }
}

MAINTENANCE = {
    "VT-ABC": {
        "last_inspection": "2026-12-20",
        "hours_flown": 12500,
        "open_issues": ["Hydraulic inspection pending"]
    },
    "VT-XYZ": {
        "last_inspection": "2026-12-22",
        "hours_flown": 9800,
        "open_issues": []
    }
}

GATES = {
    "B12": {
        "terminal": "T3",
        "airport": "DEL",
        "available": False
    },
    "B14": {
        "terminal": "T3",
        "airport": "DEL",
        "available": True
    },
    "A05": {
        "terminal": "T2",
        "airport": "BOM",
        "available": False
    }
}

WEATHER = {
    "DEL": {
        "condition": "Fog",
        "visibility_km": 0.5,
        "wind_kmph": 8,
        "temperature_c": 12
    },
    "BOM": {
        "condition": "Clear",
        "visibility_km": 10,
        "wind_kmph": 12,
        "temperature_c": 28
    },
    "BLR": {
            "condition": "Fog",
            "visibility_km": 0.5,
            "wind_kmph": 20,
            "temperature_c": 30
    }
}