from hello import greet, main


def test_default():
    assert greet() == "Hello, world!"


def test_name():
    assert greet("Casey") == "Hello, Casey!"


def test_main_with_name():
    assert main(["hello.py", "Casey"]) == "Hello, Casey!"


def test_main_without_name():
    assert main(["hello.py"]) == "Hello, world!"
