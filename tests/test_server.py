from server import handle_command


def test_handle_command():
    assert handle_command("PING") == "PONG"
    assert handle_command("ECHO") == ""
    assert handle_command("UNKNOWN") == "UNKNOWN"
    assert handle_command("ECHO", "BRIAN") == "BRIAN"
    
