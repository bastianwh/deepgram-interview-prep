import pytest
from ask import load_transcripts


def test_load_transcripts_returns_content(tmp_path):
    transcripts_dir = tmp_path / "transcripts"
    transcripts_dir.mkdir()
    (transcripts_dir / "interview.txt").write_text("[Speaker 0] Hello from Deepgram")

    result = load_transcripts(str(transcripts_dir))

    assert "Hello from Deepgram" in result
    assert "=== interview ===" in result


def test_load_transcripts_combines_multiple(tmp_path):
    transcripts_dir = tmp_path / "transcripts"
    transcripts_dir.mkdir()
    (transcripts_dir / "a.txt").write_text("First transcript")
    (transcripts_dir / "b.txt").write_text("Second transcript")

    result = load_transcripts(str(transcripts_dir))

    assert "First transcript" in result
    assert "Second transcript" in result
    assert "=== a ===" in result
    assert "=== b ===" in result


def test_load_transcripts_exits_when_empty(tmp_path):
    empty_dir = tmp_path / "empty"
    empty_dir.mkdir()

    with pytest.raises(SystemExit):
        load_transcripts(str(empty_dir))


def test_load_transcripts_ignores_non_txt(tmp_path):
    transcripts_dir = tmp_path / "transcripts"
    transcripts_dir.mkdir()
    (transcripts_dir / "interview.txt").write_text("Real content")
    (transcripts_dir / "interview.json").write_text('{"raw": "data"}')

    result = load_transcripts(str(transcripts_dir))

    assert "Real content" in result
    assert '"raw"' not in result
