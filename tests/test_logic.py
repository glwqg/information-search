import pytest
from app.logic import search_inf

MOCK_MESSAGES = [
    {"channel": "IT_News", "text": "Новый релиз IT продуктов"},  
    {"channel": "Finance", "text": "Курс доллара и IT сектор"},
    {"channel": "Chat", "text": "Купил кофе"}
]

def test_search_success():
    assert len(search_inf(MOCK_MESSAGES, "IT")) == 2

def test_search_case_insensitive():
    assert len(search_inf(MOCK_MESSAGES, "it")) == 2

def test_search_empty_input():
    with pytest.raises(ValueError):
        search_inf(MOCK_MESSAGES, "")

def test_search_random_symbols():
    with pytest.raises(ValueError):
        search_inf(MOCK_MESSAGES, "!$#24%*")





