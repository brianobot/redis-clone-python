from __future__ import annotations
from typing import TypeAlias, Union


NestedList: TypeAlias = list[Union[str, int, float, bool, None, "NestedList"]]
SerializeableType = str | int | float | bool | None | NestedList

def encode_string(value: str) -> str:
    # https://redis.io/docs/latest/develop/reference/protocol-spec/#simple-strings
    return f"+{value}\r\n"
    
def decode_string(value: str) -> str:
    # https://redis.io/docs/latest/develop/reference/protocol-spec/#simple-strings
    return value.rstrip("\r\n").lstrip("+")

def encode_integer(value: int) -> str:
     # https://redis.io/docs/latest/develop/reference/protocol-spec/#integers
    return f":{value}\r\n"

def decode_integer(value: str) -> int:
    # https://redis.io/docs/latest/develop/reference/protocol-spec/#integers
    return int(value.rstrip("\r\n").lstrip(":"))

def encode_bulk_string(value: str) -> str:
    # https://redis.io/docs/latest/develop/reference/protocol-spec/#bulk-strings
    return f"${len(value.encode())}\r\n{value}\r\n"

def decode_bulk_string(value: str) -> str | None:
    # https://redis.io/docs/latest/develop/reference/protocol-spec/#bulk-strings
    # https://redis.io/docs/latest/develop/reference/protocol-spec/#null-bulk-strings
    head, *body, = value.split("\r\n")
    if int(head.lstrip("$")) == -1:
        return None
    return body[0]

def encode_array(values: NestedList | None) -> str:
    # https://redis.io/docs/latest/develop/reference/protocol-spec/#arrays
    if not values:
        # this handles the case for None
        return "$-1\r\n"
    encoded_data = "".join([encode_data(value, True) for value in values])
    return f"*{len(values)}\r\n{encoded_data}"

def decode_array(value: str) -> NestedList | None:
    # https://redis.io/docs/latest/develop/reference/protocol-spec/#arrays
    if value == "*-1\r\n":
        return None
    head, *_ = value.split("\r\n")
    data_len = int(head.lstrip("*"))
    body = value.lstrip(head).lstrip("\r\n")
    data = extract_data(body, data_len)
    return [decode_data(i) for i in data]
   
def extract_data(value: str, length: int) -> list[str]:
    # :1\r\n:2\r\n:3\r\n  3
    return [f"{x}\r\n" for x in value.split("\r\n") if x]
    
def encode_bool(value: bool) -> str:
    return f"#{'t' if value else 'f'}\r\n"
    
def decode_bool(value: str) -> bool:
    return True if value.lstrip("#").rstrip("\r\n") == 't' else False    

def encode_double(value: float) -> str:
    return f",{value}\r\n"

def decode_double(value: str) -> float:
    return float(value.lstrip(",").rstrip("\r\n"))

def encode_data(value: SerializeableType, use_bulk: bool = False) -> str: # noqa
    if value is None:
        return "$-1\r\n"
        
    if isinstance(value, str):   
        length = len(value.split(" "))
        if length > 1:
            use_bulk = True
            value: list[SerializeableType] = value.split(" ") # noqa
    
    if isinstance(value, bool):
        return encode_bool(value)
    elif isinstance(value, int):
        return encode_integer(value)
    elif isinstance(value, float):
        return encode_double(value)
    elif isinstance(value, str):
        if use_bulk:
            return encode_bulk_string(value)
        return encode_string(value)
    else:
        return encode_array(value)

def decode_data(value: str) -> SerializeableType:
    if value.startswith("+"):
        return decode_string(value)
    elif value.startswith("$"):
        return decode_bulk_string(value)
    elif value.startswith(":"):
        return decode_integer(value)
    elif value.startswith("#"):
        return decode_bool(value)
    elif value.startswith(","):
        return decode_double(value)
    elif value.startswith("*"):
        return decode_array(value)
    else:
        return None

