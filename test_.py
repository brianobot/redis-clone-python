from serialize import encode_data, decode_data


def test_encode_string():
    assert encode_data("OK") == "+OK\r\n"
    assert encode_data("Brian", use_bulk=True) == "$5\r\nBrian\r\n"
    
def test_decode_string():
    assert decode_data("+OK\r\n") == "OK"
    assert decode_data("$-1\r\n") is None
    assert decode_data("$0\r\n\r\n") == ""
    assert decode_data("+hello world\r\n") == "hello world"
    
def test_encode_integer():
    assert encode_data(0) == ":0\r\n"
    assert encode_data(1000) == ":1000\r\n"
    
def test_decode_integer():
    assert decode_data(":0\r\n") == 0
    assert decode_data(":1000\r\n ") == 1000
    
def test_encode_bool():
    assert encode_data(True) == "#t\r\n"
    assert encode_data(False) == "#f\r\n"
    
def test_decode_bool():
    assert decode_data("#t\r\n") is True
    assert decode_data("#f\r\n") is False
    
def test_encode_double():
    assert encode_data(0.23) == ",0.23\r\n"
    assert encode_data(223.423) == ",223.423\r\n"
    
def test_decode_double():
    assert decode_data(",0.23\r\n") == 0.23
    assert decode_data(",223.423\r\n") == 223.423
    
def test_encode_array():
    assert encode_data([1, 2, 3]) == "*3\r\n:1\r\n:2\r\n:3\r\n"
    assert encode_data([1, [1, 2, 3]]) == "*2\r\n:1\r\n*3\r\n:1\r\n:2\r\n:3\r\n"
    
    
def test_decode_array():
    assert decode_data("*3\r\n:1\r\n:2\r\n:3\r\n") == [1, 2, 3]
    assert decode_data("*2\r\n:1\r\n*3\r\n:1\r\n:2\r\n:3\r\n") == [1, [1, 2, 3]]