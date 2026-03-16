import sys
import os
import yt_dlp


def fetch_audio(url: str) -> dict:
    os.makedirs("audio", exist_ok=True)

    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": "audio/%(id)s.%(ext)s",
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        video_id = info["id"]
        title = info.get("title", video_id)

    audio_path = f"audio/{video_id}.mp3"
    print(f"Downloaded: {title}")
    print(f"Saved to: {audio_path}")
    return {"path": audio_path, "video_id": video_id, "title": title}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python fetch_audio.py <youtube_url>")
        sys.exit(1)
    fetch_audio(sys.argv[1])
