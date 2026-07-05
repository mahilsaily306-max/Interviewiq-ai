def test_validate_email_valid():
    from app.validators import validate_email
    assert validate_email("user@example.com") is True


def test_validate_email_invalid():
    from app.validators import validate_email
    assert validate_email("not-an-email") is False


def test_validate_email_empty():
    from app.validators import validate_email
    assert validate_email("") is False


def test_validate_password_too_short():
    from app.validators import validate_password
    valid, msg = validate_password("Ab1")
    assert valid is False
    assert "8 characters" in msg


def test_validate_password_no_letter():
    from app.validators import validate_password
    valid, msg = validate_password("12345678")
    assert valid is False
    assert "letter" in msg


def test_validate_password_no_number():
    from app.validators import validate_password
    valid, msg = validate_password("abcdefgh")
    assert valid is False
    assert "number" in msg


def test_validate_password_valid():
    from app.validators import validate_password
    valid, msg = validate_password("Password1")
    assert valid is True
    assert msg == ""


def test_validate_password_exactly_eight():
    from app.validators import validate_password
    valid, msg = validate_password("Pass1234")
    assert valid is True


def test_validate_username_too_short():
    from app.validators import validate_username
    valid, msg = validate_username("ab")
    assert valid is False
    assert "3 characters" in msg


def test_validate_username_invalid_chars():
    from app.validators import validate_username
    valid, msg = validate_username("user name!")
    assert valid is False
    assert "letters, numbers" in msg


def test_validate_username_valid():
    from app.validators import validate_username
    assert validate_username("valid_user-123") == (True, "")


def test_validate_username_underscore():
    from app.validators import validate_username
    assert validate_username("hello_world") == (True, "")


def test_validate_file_type_allowed():
    from app.validators import validate_file_type
    assert validate_file_type("document.pdf", {"pdf", "docx", "txt"}) is True
    assert validate_file_type("notes.txt", {"pdf", "docx", "txt"}) is True


def test_validate_file_type_not_allowed():
    from app.validators import validate_file_type
    assert validate_file_type("evil.exe", {"pdf", "docx", "txt"}) is False


def test_validate_file_type_no_extension():
    from app.validators import validate_file_type
    assert validate_file_type("noext", {"pdf", "docx", "txt"}) is False


def test_validate_file_type_case_insensitive():
    from app.validators import validate_file_type
    assert validate_file_type("Document.PDF", {"pdf", "docx", "txt"}) is True


def test_validate_file_size_under():
    from app.validators import validate_file_size
    assert validate_file_size(500, 1000) is True


def test_validate_file_size_equal():
    from app.validators import validate_file_size
    assert validate_file_size(1000, 1000) is True


def test_validate_file_size_over():
    from app.validators import validate_file_size
    assert validate_file_size(1001, 1000) is False


def test_validate_file_size_zero():
    from app.validators import validate_file_size
    assert validate_file_size(0, 1000) is True


def test_sanitize_html():
    from app.validators import sanitize_html
    assert sanitize_html("<script>alert('xss')</script>") == "&lt;script&gt;alert(&#x27;xss&#x27;)&lt;/script&gt;"


def test_sanitize_html_plain_text():
    from app.validators import sanitize_html
    assert sanitize_html("hello world") == "hello world"


def test_sanitize_html_empty():
    from app.validators import sanitize_html
    assert sanitize_html("") == ""
