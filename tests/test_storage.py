import pytest
from app.storage import save_search_history

def test_save_search_history(tmp_path):
    file_path = tmp_path / "history.txt"
    keyword = "python"

    save_search_history(keyword, str(file_path))

    assert file_path.exists()
    content = file_path.read_text(encoding="utf-8")
    assert keyword in content