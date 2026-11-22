from main import normalize, hash_password, check_password, level_of, mask_word


def test_normalize_text():
    assert normalize("  Привет,   МИР!  ") == "привет мир"


def test_normalize_empty():
    assert normalize("") == ""
    assert normalize(None) == ""


def test_hash_password_format():
    hashed = hash_password("secret123")
    assert "$" in hashed
    assert hashed != "secret123"


def test_check_password_valid():
    hashed = hash_password("secret123")
    assert check_password("secret123", hashed) is True


def test_check_password_invalid():
    hashed = hash_password("secret123")
    assert check_password("wrong_pass", hashed) is False
    assert check_password("secret123", "invalid_format") is False


def test_level_of_boundary():
    assert level_of(0) == 1
    assert level_of(99) == 1
    assert level_of(100) == 2
    assert level_of(250) == 3


def test_mask_word_standard():
    assert mask_word("apple") == "a _ _ _ e (5 букв)"


def test_mask_word_short():
    assert mask_word("go") == "g _ (2 букв)"
