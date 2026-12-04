import os
import shutil
from pydub import AudioSegment

# Robust FFmpeg/FFprobe detection
ffmpeg_path = shutil.which("ffmpeg")
ffprobe_path = shutil.which("ffprobe")

# Fallback to common installation path if not in PATH
chocolatey_bin = r"C:\ProgramData\chocolatey\bin"
if not ffmpeg_path and os.path.exists(os.path.join(chocolatey_bin, "ffmpeg.exe")):
    ffmpeg_path = os.path.join(chocolatey_bin, "ffmpeg.exe")
if not ffprobe_path and os.path.exists(os.path.join(chocolatey_bin, "ffprobe.exe")):
    ffprobe_path = os.path.join(chocolatey_bin, "ffprobe.exe")

ffmpeg_dir = None
if ffmpeg_path:
    ffmpeg_dir = os.path.dirname(ffmpeg_path)
    AudioSegment.converter = ffmpeg_path
    if ffmpeg_dir not in os.environ["PATH"]:
        os.environ["PATH"] = ffmpeg_dir + os.pathsep + os.environ["PATH"]
    print(f"Using FFmpeg at: {ffmpeg_path}")

if ffprobe_path:
    ffprobe_dir = os.path.dirname(ffprobe_path)
    if ffprobe_dir not in os.environ["PATH"]:
        os.environ["PATH"] = ffprobe_dir + os.pathsep + os.environ["PATH"]
    print(f"Using FFprobe at: {ffprobe_path}")

if not ffmpeg_path or not ffprobe_path:
    print("WARNING: FFmpeg or FFprobe not found. Pydub, Whisper, and yt-dlp might fail.")

import yt_dlp

DOWNLOAD_DIR = 'downloads'
os.makedirs(DOWNLOAD_DIR,exist_ok = True)

def download_youtube_audio(url: str) -> str:
    # We download the best audio available without using yt-dlp's post-processors
    # because they often fail on Windows with FFmpeg/FFprobe path issues.
    # Instead, we will convert it ourselves using pydub.
    output_path = os.path.join(DOWNLOAD_DIR, "%(title)s.%(ext)s")
    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": output_path,
        "quiet": True,
        "ffmpeg_location": ffmpeg_dir,
        "noplaylist": True,
        "restrictfilenames": True,
        "nocheckcertificate": True,
        "extractor_args": {"youtube": {"player_client": ["android", "ios", "web"]}},
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        raw_filename = ydl.prepare_filename(info)
    
    # Now we convert the raw download to our standard 16kHz mono WAV
    print(f"Downloaded: {raw_filename}. Converting to WAV...")
    wav_path = convert_to_wav(raw_filename)
    
    # Cleanup raw file
    if os.path.exists(raw_filename) and raw_filename != wav_path:
        os.remove(raw_filename)
        
    return wav_path


def fetch_youtube_transcript(url: str) -> str:
    """Fallback: fetch captions directly via youtube-transcript-api when audio download is blocked."""
    import re
    from youtube_transcript_api import YouTubeTranscriptApi

    match = re.search(r"(?:v=|youtu\.be/|shorts/)([A-Za-z0-9_-]{11})", url)
    if not match:
        raise ValueError("Could not extract YouTube video ID from URL.")
    video_id = match.group(1)

    ytt_api = YouTubeTranscriptApi()
    transcript_list = ytt_api.fetch(video_id)
    return " ".join(snippet.text for snippet in transcript_list)



def convert_to_wav(input_path: str) -> str:
    """Convert any audio/video file to WAV format using pydub."""
    output_path = os.path.splitext(input_path)[0] + "_converted.wav"
    audio = AudioSegment.from_file(input_path)
    audio = audio.set_channels(1).set_frame_rate(16000) #16khz
    audio.export(output_path, format="wav")
    return output_path



def chunk_audio(wav_path : str , chunk_minutes : int = 10) -> list:
    audio = AudioSegment.from_wav(wav_path)
    chunk_ms = chunk_minutes * 60 * 1000 

    chunks = []

    for i, start in enumerate(range(0,len(audio),chunk_ms)):
        chunk = audio[start : start + chunk_ms]
        chunk_path = f"{wav_path}_chunk_{i}.wav"
        chunk.export(chunk_path , format = "wav")

        chunks.append(chunk_path)
    
    return chunks

def process_input(source: str) -> list:
    if source.startswith("http://") or source.startswith("https://"):
        print("Detected YouTube URL. Downloading audio...")
        wav_path = download_youtube_audio(source)
    else:
        print("Detected local file. Converting to WAV...")
        wav_path = convert_to_wav(source)

    print("Chunking audio...")
    chunks = chunk_audio(wav_path)
    print(f"Audio ready — {len(chunks)} chunk(s) created.")
    return chunks


