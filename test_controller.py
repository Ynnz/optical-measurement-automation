import controller

def test_find_optimal_position():
    results = [(2.0, 30.0), (4.0, 90.0), (8.0, 50.0)]

    assert controller.find_optimal_position(results) == (4.0, 90.0)

def test_save_results(tmp_path):
    filename = tmp_path / "test_measurements.csv"
    results = [(2.0, 30.0), (4.0, 90.0)]
    controller.save_results(results, filename)
    assert filename.exists()
    content = filename.read_text()
    assert content == "position,intensity\n2.0,30.0\n4.0,90.0\n"    








