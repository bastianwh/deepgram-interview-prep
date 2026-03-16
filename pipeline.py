import sys
from fetch_audio import fetch_audio
from transcribe import transcribe_file


def run(url: str):
    print(f"Fetching audio from: {url}")
    result = fetch_audio(url)

    print(f"\nTranscribing: {result['path']}")
    transcribe_file(result["path"], name=result["video_id"], title=result["title"])

    print("\nDone! Ask questions with:")
    print('  python ask.py "What does Deepgram\'s founder think about voice AI?"')


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python pipeline.py <youtube_url>")
        sys.exit(1)
    run(sys.argv[1])
