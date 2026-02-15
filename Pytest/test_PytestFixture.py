import pytest

@pytest.fixture(scope="function")
def before_each():
    print("Before each test (function scope)")
    yield
    print("After each test")

@pytest.fixture(scope="class")
def before_class():
    print("Before class (class scope)")
    yield
    print("After class")

@pytest.fixture(scope="module")
def before_module():
    print("Before module (module scope)")
    yield
    print("After module")

@pytest.fixture(scope="session")
def before_session():
    print("Before all tests (session scope)")
    yield
    print("After all tests")

class TestSomething:
    def test_one(self, before_each, before_class, before_module, before_session):
        print("test_one")
        assert True

    def test_two(self, before_each, before_class, before_module, before_session):
        print("test_two")
        assert True