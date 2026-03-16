import sys
import os
import glob
import anthropic
from dotenv import load_dotenv

load_dotenv()

SYSTEM_PROMPT = """You are an expert assistant helping someone prepare for a job interview at Deepgram, a leading voice AI company.

You have access to transcripts of interviews with Deepgram's founder. Use these to answer questions about:
- Deepgram as a company: mission, products, vision, culture, and history
- The voice AI market: trends, competitors, and opportunities
- Interview preparation: what the Deepgram team values, how to stand out as a candidate

Ground your answers in specific quotes or insights from the transcripts. Be direct and actionable."""


def load_transcripts(transcripts_dir: str = "transcripts") -> str:
    files = sorted(glob.glob(os.path.join(transcripts_dir, "*.txt")))
    if not files:
        print(f"No transcripts found in {transcripts_dir}/. Run pipeline.py first.")
        sys.exit(1)

    parts = []
    for path in files:
        name = os.path.splitext(os.path.basename(path))[0]
        with open(path) as f:
            content = f.read().strip()
        parts.append(f"=== {name} ===\n{content}")

    return "\n\n".join(parts)


def ask(question: str, transcripts_dir: str = "transcripts"):
    transcripts = load_transcripts(transcripts_dir)
    client = anthropic.Anthropic()

    with client.messages.stream(
        model="claude-opus-4-6",
        max_tokens=2048,
        thinking={"type": "adaptive"},
        system=[
            {
                "type": "text",
                "text": f"{SYSTEM_PROMPT}\n\n<transcripts>\n{transcripts}\n</transcripts>",
                "cache_control": {"type": "ephemeral"},
            }
        ],
        messages=[{"role": "user", "content": question}],
    ) as stream:
        for text in stream.text_stream:
            print(text, end="", flush=True)
    print()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print('Usage: python ask.py "<question>"')
        sys.exit(1)
    ask(" ".join(sys.argv[1:]))
