from conftest import run_notebook

NB = "travel_insurance_eligibility.ipynb"


def one(age, *extra):
    """Run one traveller, then quit."""
    return run_notebook(NB, ["Ali", str(age), *extra, "quit"])


def test_under_18_needs_guardian():
    out = one(17)
    assert "A parent or guardian must apply." in out
    assert "Insurance Package" not in out


def test_standard_band_edges():
    for age in (18, 35):
        assert "eligible for Standard Insurance" in one(age)


def test_premium_domestic():
    out = one(36, "D")
    assert "eligible for Premium Insurance" in out
    assert "free baggage" in out


def test_premium_international():
    out = one(60, "I")
    assert "eligible for Premium Insurance" in out
    assert "free medical" in out


def test_senior():
    out = one(61)
    assert "eligible for Senior Insurance" in out
    assert "Additional medical assessment is required." in out


def test_negative_age():
    assert "Invalid age!" in one(-1)


def test_destination_is_validated():
    out = one(45, "x", "d")
    assert out.count("WRONG INPUT... Please answer again.") == 1
    assert "free baggage" in out


def test_quit_is_case_insensitive():
    out = run_notebook(NB, ["QUIT"])
    assert "Thank you for using TravelSecure Inc." in out
    assert "Age" not in out
