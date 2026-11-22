from unittest.mock import patch
import pytest
from main import build_questions, get_stats


@patch("main.get_words")
def test_build_questions_empty_dict(mock_get_words):
    mock_get_words.return_value = []
    with pytest.raises(ValueError):
        build_questions(1, "choice", "en")


@patch("main.get_words")
def test_build_questions_cards_mode(mock_get_words):
    mock_get_words.return_value = [
        {"id": 1, "word": "apple", "translation": "яблоко"},
        {"id": 2, "word": "house", "translation": "дом"},
    ]
    questions = build_questions(1, "cards", "en")
    assert len(questions) == 2
    assert questions[0]["options"] == []


@patch("main.get_words")
def test_build_questions_choice_mode(mock_get_words):
    mock_get_words.return_value = [
        {"id": 1, "word": "apple", "translation": "яблоко"},
        {"id": 2, "word": "house", "translation": "дом"},
        {"id": 3, "word": "water", "translation": "вода"},
        {"id": 4, "word": "book", "translation": "книга"},
    ]
    questions = build_questions(1, "choice", "en")
    assert len(questions[0]["options"]) == 4
    assert questions[0]["answer"] in questions[0]["options"]


@patch("main.execute_query")
def test_get_stats_accuracy_normal(mock_exec):
    mock_exec.return_value = [{"total": 15, "learned": 5, "correct": 15, "wrong": 5}]
    stats = get_stats(1, "en")
    assert stats["accuracy"] == 75


@patch("main.execute_query")
def test_get_stats_accuracy_zero(mock_exec):
    mock_exec.return_value = [{"total": 15, "learned": 0, "correct": 0, "wrong": 0}]
    stats = get_stats(1, "en")
    assert stats["accuracy"] == 0
