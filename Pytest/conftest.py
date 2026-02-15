import pytest

@pytest.fixture(scope="module")
def prework_module():
    print("Before test for module")
    return "module pass"

@pytest.fixture(scope="class")
def prework_class():
    print("Before test for class")
    return "class pass"

@pytest.fixture(scope="function")
def prework_function():
    print("Before test for function")
    return "function pass"

@pytest.fixture(scope="session")
def prework_session():
    print("Before test for session")
    return "session pass"