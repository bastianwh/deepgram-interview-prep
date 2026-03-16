from unittest.mock import MagicMock
from transcribe import format_transcript


def _mock_response(utterances=None, plain_transcript=""):
    response = MagicMock()
    response.results.utterances = utterances
    response.results.channels[0].alternatives[0].transcript = plain_transcript
    return response


def test_format_transcript_with_utterances():
    utterances = [
        MagicMock(speaker=0, transcript="Hello, welcome to the show."),
        MagicMock(speaker=1, transcript="Thanks for having me."),
    ]
    result = format_transcript(_mock_response(utterances=utterances))

    assert "[Speaker 0] Hello, welcome to the show." in result
    assert "[Speaker 1] Thanks for having me." in result


def test_format_transcript_fallback_when_no_utterances():
    result = format_transcript(_mock_response(plain_transcript="Plain transcript text."))

    assert result == "Plain transcript text."


def test_format_transcript_multiple_speakers():
    utterances = [
        MagicMock(speaker=0, transcript="First speaker."),
        MagicMock(speaker=1, transcript="Second speaker."),
        MagicMock(speaker=0, transcript="First speaker again."),
    ]
    result = format_transcript(_mock_response(utterances=utterances))
    lines = result.split("\n")

    assert len(lines) == 3
    assert lines[0] == "[Speaker 0] First speaker."
    assert lines[1] == "[Speaker 1] Second speaker."
    assert lines[2] == "[Speaker 0] First speaker again."
