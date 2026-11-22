from unittest.mock import patch
import pytest
from main import add_word, get_words, delete_word, update_word_progress


def test_add_word_empty():
    with pytest.raises(ValueError):
        add_word(1, "", "яблоко", "en")


@patch("main.execute_query")
def test_add_word_duplicate(mock_exec):
    mock_exec.return_value = [{"id": 5}]
    with pytest.raises(ValueError):
        add_word(1, "apple", "яблоко", "en")


@patch("main.execute_query")
def test_add_word_valid(mock_exec):
    mock_exec.side_effect = [[], 1]
    add_word(1, "sky", "небо", "en")
    assert mock_exec.call_count == 2


@patch("main.execute_query")
def test_get_words_search(mock_exec):
    mock_exec.return_value = [{"id": 1, "word": "book", "translation": "книга"}]
    rows = get_words(1, lang="en", search="book")
    assert len(rows) == 1


@patch("main.execute_query")
def test_delete_word_query(mock_exec):
    delete_word(10, 1)
    mock_exec.assert_called_once()


@patch("main.execute_query")
def test_update_word_progress_correct(mock_exec):
    update_word_progress(1, is_right=True)
    assert "correct_count + 1" in mock_exec.call_args[0][0]


@patch("main.execute_query")
def test_update_word_progress_wrong(mock_exec):
    update_word_progress(1, is_right=False)
    assert "learned = FALSE" in mock_exec.call_args[0][0]
