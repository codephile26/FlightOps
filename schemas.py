# Declares and describes the tools for the model

FLIGHT_STATUS_SCHEMA = {
    "name": "get_flight_status",
    "description": (
        "Returns the current status of a specific flight, "
        "including departure airport, arrival airport, gate, "
        "departure time, delay in minutes and aircraft tail number. "
        "Use this tool when the user asks about a flight's status "
        "or needs its flight-specific operational details."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "flight_number": {
                "type": "string",
                "description": "Flight number, such as AI203"
            }
        },
        "required": ["flight_number"]
    }
}

SEARCH_PASSENGER_SCHEMA = {
    "name": "search_passenger",
    "description": (
        "Returns a passenger's details like booking reference, flight number, seat and destination using their name."
        "Use this tool when a user asks about a passenger's booking or seat."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "name": {
                "type": "string",
                "description": "Full passenger name"
            }
        },
        "required": ["name"]
    }
}

MAINTENANCE_HISTORY_SCHEMA = {
    "name": "maintenance_history",
        "description": (
        "Returns the last inspection date, hours flown and open "
        "maintenance issues for a specific aircraft. Use when "
        "checking aircraft maintenance or readiness to fly."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "tail_number": {
                    "type": "string",
                    "description": "Aircraft tail number, such as VT-ABC"
                }
            },
            "required": ["tail_number"]
        }
}

GATE_SCHEMA = {
    "name": "find_available_gate",
    "description": (
        "Finds an available gate in a specified terminal. "
        "Use when the user needs an open or unoccupied gate."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "terminal": {
                "type": "string",
                "description": "Terminal identifier, such as T3"
            }
        },
        "required": ["terminal"]
    }
}

WEATHER_SCHEMA = {
    "name": "get_weather",
    "description": (
        "Returns weather conditions, visibility, wind speed and "
        "temperature at a specified airport. Use when assessing "
        "weather conditions or potential weather-related delays."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "airport": {
                "type": "string",
                "description": "Airport code, such as DEL or BOM"
            }
        },
        "required": ["airport"]
    }
}

AIRCRAFT_SCHEMA = {
    "name": "lookup_aircraft",
    "description": (
        "Returns general specifications for an aircraft type, "
        "including manufacturer, capacity, dimensions and fuel "
        "capacity. Use for aircraft model specifications, not "
        "individual aircraft maintenance history."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "aircraft_type": {
                "type": "string",
                "description": "Aircraft model, such as A320 or B737"
            }
        },
        "required": ["aircraft_type"]
    }
}

TOOL_SCHEMAS = [
    FLIGHT_STATUS_SCHEMA,
    SEARCH_PASSENGER_SCHEMA,
    MAINTENANCE_HISTORY_SCHEMA,
    GATE_SCHEMA,
    WEATHER_SCHEMA,
    AIRCRAFT_SCHEMA
]

