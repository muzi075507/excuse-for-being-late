from main import best_line, EXCUSES

def test_one_line_excuse():
    line = best_line()
    assert "\n" not in line
    assert line.startswith("Sorry I'm late")
    assert len(line) <= 200

def test_all_candidates_single_line():
    assert all("\n" not in e for e in EXCUSES)
