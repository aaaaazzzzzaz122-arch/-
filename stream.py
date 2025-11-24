import subprocess

STREAM_URL = "$STREAM_URL"
STREAM_KEY = "$STREAM_KEY"

AUDIO_FILE = "hosary_baqara_6h.mp3"

cmd = [
    "ffmpeg",
    "-re",
    "-i", AUDIO_FILE,
    "-ac", "2",
    "-ar", "44100",
    "-acodec", "aac",
    "-b:a", "128k",
    "-f", "flv",
    STREAM_URL + "/" + STREAM_KEY
]

subprocess.call(cmd)
