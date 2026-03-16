import sys
import os
import json
from deepgram import DeepgramClient, ListenV1Response
from dotenv import load_dotenv

load_dotenv()


def format_transcript(response: ListenV1Response) -> str:
    utterances = response.results.utterances
    if utterances:
        lines = [f"[Speaker {u.speaker}] {u.transcript}" for u in utterances]
        return "\n".join(lines)
    return response.results.channels[0].alternatives[0].transcript


def transcribe_file(audio_path: str, name: str = None, title: str = None) -> str:
    client = DeepgramClient(api_key=os.environ["DEEPGRAM_API_KEY"])

    with open(audio_path, "rb") as f:
        audio_bytes = f.read()

    print("Transcribing with Deepgram nova-3...")
    response = client.listen.v1.media.transcribe_file(
        request=audio_bytes,
        model="nova-3",
        smart_format=True,
        diarize=True,
        utterances=True,
        punctuate=True,
    )

    transcript_name = name or os.path.splitext(os.path.basename(audio_path))[0]
    os.makedirs("transcripts", exist_ok=True)

    json_path = f"transcripts/{transcript_name}.json"
    txt_path = f"transcripts/{transcript_name}.txt"

    with open(json_path, "w") as f:
        json.dump(response.model_dump(), f, indent=2)

    header = f"Title: {title}\n\n" if title else ""
    formatted = header + format_transcript(response)
    with open(txt_path, "w") as f:
        f.write(formatted)

    print(f"Transcript saved to: {txt_path}")
    return txt_path


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python transcribe.py <audio_file> [name]")
        sys.exit(1)
    audio = sys.argv[1]
    name = sys.argv[2] if len(sys.argv) > 2 else None
    transcribe_file(audio, name)
