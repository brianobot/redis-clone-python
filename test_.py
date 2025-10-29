import pytest 

from serialize import encode_data, decode_data


def test_encode_string():
    assert encode_data("OK") == "+OK\r\n"
    
def test_decode_string():
    assert decode_data("+OK\r\n") == "OK"
    assert decode_data("$-1\r\n") is None
    assert decode_data("$0\r\n\r\n") == ""
    assert decode_data("+hello world\r\n") == "hello world"