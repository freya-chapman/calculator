"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide



def process_calculation(operation, a_text, b_text):
    #Return (status, result, error_code) for one calculation.
    operation = operation.strip()
    if operation != "add":
        if operation != "subtract":
            if operation != "multiply":
                if operation != "divide":
                    return ("ERROR", "", "UNKNOWN_OPERATION")

    try:
        a = float(a_text.strip())
    except ValueError:
        return ("ERROR", "", "INVALID_NUMBER")

    try:
        b = float(b_text.strip())
    except ValueError:
        return ("ERROR", "", "INVALID_NUMBER")

    if operation == "divide" and b == 0:
        return ("ERROR", "", "DIVISION_BY_ZERO")

    
    if operation == "add":
        result = add(a,b)
    elif operation == "subtract":
        result = subtract(a,b)
    elif operation == "multiply":
        result = multiply(a,b)
    elif operation == "divide":
        result = divide(a,b)
    
    return ("OK", result, "")
    

    
    raise NotImplementedError("Complete process_calculation for the coursework")
