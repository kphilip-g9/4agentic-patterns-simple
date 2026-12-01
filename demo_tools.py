
from tools import tool


# --------------------------------
# WEATHER TOOLS
# --------------------------------

WEATHER = {
    "bengaluru": {
        "temperature": 24,
        "condition": "Cloudy",
        "humidity": 72
    },
    "chennai": {
        "temperature": 31,
        "condition": "Sunny",
        "humidity": 65
    },
    "mumbai": {
        "temperature": 29,
        "condition": "Rainy",
        "humidity": 84
    },
    "delhi": {
        "temperature": 18,
        "condition": "Foggy",
        "humidity": 70
    }
}


@tool
def get_weather(city: str):
    """Get the temperature, condition and humidity for a city."""
    city = city.lower()

    if city not in WEATHER:
        return {"error": "City not found"}

    return WEATHER[city]


# --------------------------------
# IDENTITY GOVERNANCE TOOLS
# --------------------------------

EMPLOYEES = {
    101: {
        "name": "Alice",
        "department": "Finance",
        "role": "Financial Analyst"
    },
    102: {
        "name": "Bob",
        "department": "Engineering",
        "role": "Software Engineer"
    }
}


ACCESS = {
    101: ["Finance Database", "HR Portal"],
    102: ["Engineering Database", "Git Repository"]
}


POLICIES = {
    "finance access": (
        "Employees in the Finance department may access the Finance Database. "
        "Other employees require explicit approval from the Finance manager."
    ),
    "hr access": (
        "Access to the HR Portal is restricted to HR employees and "
        "explicitly authorized personnel."
    )
}


@tool
def get_employee_details(employee_id: int):
    """Get an employee's name, department and job role."""
    return EMPLOYEES.get(employee_id, {"error": "Employee not found"})


@tool
def get_employee_access(employee_id: int):
    """Get the systems an employee currently has access to."""
    return ACCESS.get(employee_id, {"error": "Employee not found"})


@tool
def get_policy(policy_name: str):
    """Retrieve a company policy by its name."""
    key = policy_name.lower()

    if key not in POLICIES:
        return {"error": "Policy not found"}

    return POLICIES[key]
