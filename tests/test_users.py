from unittest.mock import patch
import pytest
from main import register_user, login_user, set_language, add_xp, hash_password


def test_register_validation():
    with pytest.raises(ValueError, match="минимум 3 символа"):
        register_user("ab", "123456")
    with pytest.raises(ValueError, match="минимум 6 символов"):
        register_user("user1", "12345")
    with pytest.raises(ValueError, match="зарезервирован"):
        register_user("guest", "123456")


@patch("main.add_start_words")
@patch("main.execute_query")
def test_register_valid_user(mock_exec, mock_start_words):
    mock_exec.side_effect = [
        [],
        [{"id": 10, "username": "alex", "xp": 0, "lang": "en"}],
    ]
    user = register_user("alex", "123456")
    assert user["username"] == "alex"
    mock_start_words.assert_called_once_with(10)


@patch("main.execute_query")
def test_login_valid_user(mock_exec):
    stored_hash = hash_password("mypassword")
    mock_exec.return_value = [
        {"id": 1, "username": "alex", "xp": 50, "lang": "en", "password_hash": stored_hash}
    ]
    user = login_user("alex", "mypassword")
    assert user["id"] == 1
    assert "password_hash" not in user


@patch("main.execute_query")
def test_login_invalid_password(mock_exec):
    stored_hash = hash_password("mypassword")
    mock_exec.return_value = [
        {"id": 1, "username": "alex", "xp": 50, "lang": "en", "password_hash": stored_hash}
    ]
    with pytest.raises(ValueError, match="Неверный логин или пароль"):
        login_user("alex", "wrongpass")


@patch("main.execute_query")
def test_set_language_and_xp(mock_exec):
    with pytest.raises(ValueError, match="Неизвестный язык"):
        set_language(1, "xx")

    mock_exec.return_value = [{"xp": 110}]
    assert add_xp(1, 10) == 110
