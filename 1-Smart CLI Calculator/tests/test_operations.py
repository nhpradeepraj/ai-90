from operations import add, substract, multiply, divide

def test_add():
    assert add(2,3) == 5

def test_subtract():
    assert substract(10,5) == 5

def test_multiply():
    assert multiply(3,7)==21

def test_divide():
    assert divide(10,5)==2

def test_divided_by_zero():
    assert divide(10,0) is None


