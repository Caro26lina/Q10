from app import add, greet
def test_app():
    assert add(5,10)==15
def test_greet():
    assert greet("world") == "Hello, world"
    