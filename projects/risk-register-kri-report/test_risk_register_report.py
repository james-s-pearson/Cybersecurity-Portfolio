from risk_register_report import risk_category, get_change, is_approved_value, cal_score


def test_below_5_is_low():
    assert risk_category(4) == "Low"

def test_exactly_5_is_medium():
    assert risk_category(5) == "Medium"

def test_below_10_is_medium():
    assert risk_category(9) == "Medium"

def test_exactly_10_is_high():
    assert risk_category(10) == "High"

def test_below_20_is_high():
    assert risk_category(16) == "High"

def test_exactly_20_is_critical():
    assert risk_category(20) == "Critical"

def test_below_26_is_critical():
    assert risk_category(25) == "Critical"

def test_rising():
    assert get_change(9,12) == "Rising"

def test_falling():
    assert get_change(12,9) == "Falling"

def test_steady():
    assert get_change(9,9) == "Steady"

def test_1_is_approved_value():
    assert is_approved_value("1")

def test_5_is_approved_value():
    assert is_approved_value("5")

def test_6_is_not_approved_value():
    assert not is_approved_value("6")

def test_blank_is_not_approved_value():
    assert not is_approved_value("")

def test_score_calculator():
    assert cal_score("4","4") == 16
