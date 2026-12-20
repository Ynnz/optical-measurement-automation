import device_simulator

def test_maximum_intensity():
    assert device_simulator.calculate_intensity(6.0) == 100.0

def test_intensity_symmetry():
    assert device_simulator.calculate_intensity(5.0) == \
           device_simulator.calculate_intensity(7.0)
    
def test_valid_move():
    assert device_simulator.handle_command("MOVE 3.0") == "OK"
    assert device_simulator.handle_command("GET_POSITION") == "3.0000"

def test_invalid_move():
    assert device_simulator.handle_command("MOVE 12.0") == \
           "ERROR: Position out of range"

def test_unknown_command():
    assert device_simulator.handle_command("START") == "ERROR: Unknown command"

def test_measurement():
    device_simulator.handle_command("MOVE 6.0")
    assert device_simulator.handle_command("MEASURE") == "100.0000"







