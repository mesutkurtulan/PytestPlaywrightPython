import pytest

def test_first(prework_module):
    print("This is the first test")
    assert prework_module == "module pass"

@pytest.mark.smoke
def test_second(prework_class, prework_module):
    print("This is the second test")
    assert prework_module == "module pass"
    assert prework_class == "class pass"

@pytest.mark.smoke
def test_third(prework_function, prework_class, prework_module):
    print("This is the third test")
    assert prework_function == "function pass"
    assert prework_class == "class pass"
    assert prework_module == "module pass"

@pytest.mark.skip
def test_forth(prework_session, prework_function, prework_class, prework_module):
    print("This is the forth test")
    assert prework_session == "session pass"
    assert prework_function == "function pass"
    assert prework_class == "class pass"
    assert prework_module == "module pass"