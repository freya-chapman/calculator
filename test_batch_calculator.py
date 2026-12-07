from batch_calculator import process_calculation

def test_process_calculation():
	assert process_calculation("add", "10", "2") == ("OK", 12, "")

def test_subtraction():
        assert process_calculation("subtract", "10", "2") == ("OK", 8, "")

def test_multiply():
        assert process_calculation("multiply", "5", "4") == ("OK", 20, "")

def test_divide():
        assert process_calculation("divide", "8", "4") == ("OK", 2, "")

def test_negatives():
        assert process_calculation("add", "8", "-4") == ("OK", 4, "")

def test_decimals():
        assert process_calculation("multiply", "5", "2.5") == ("OK", 12.5, "")

def test_whitespaces():
        assert process_calculation("multiply ", " 20 ", "2") == ("OK", 40, "")

def test_unknownoperation():
        assert process_calculation("addition ", "10 ", "2") == ("ERROR","", "UNKNOWN_OPERATION")

def test_invalidnumberA():
        assert process_calculation("add ", "ten ", "2") == ("ERROR","", "INVALID_NUMBER")

def test_invalidnumberB():
        assert process_calculation("add ", "10", "two") == ("ERROR","", "INVALID_NUMBER")

def test_divisionbyzero():
        assert process_calculation("divide", "8", "0") == ("ERROR","", "DIVISION_BY_ZERO")

def test_orderoferrors():
        assert process_calculation("div", "eight", "0") == ("ERROR","", "UNKNOWN_OPERATION")       


