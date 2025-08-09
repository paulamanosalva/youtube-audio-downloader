import os
import subprocess
import yt_dlp
import sys
import shutil

def get_ffmpeg_path():

    local_ffmpeg = os.path.join(os.path.dirname(os.path.realpath(__file__)), 'ffmpeg', 'bin', 'ffmpeg.exe')
    if os.path.isfile(local_ffmpeg):
        return local_ffmpeg

    ffmpeg_in_path = shutil.which("ffmpeg")
    if ffmpeg_in_path:
        return ffmpeg_in_path

    raise FileNotFoundError("❌ No se encontró ffmpeg. Instálalo o colócalo en 'ffmpeg/bin/'.")

def normalize_audio(file_path, is_flac=False):
    ffmpeg_path = get_ffmpeg_path()
    ext = '.flac' if is_flac else '.mp3'
    temp_path = file_path.replace(ext, f'_normalized{ext}')
    command = [
        ffmpeg_path,
        '-i', file_path,
        '-af', 'loudnorm',
        '-y',
        temp_path
    ]
    try:
        subprocess.run(command, check=True)
        os.replace(temp_path, file_path)
        print(f"✅ Normalized: {file_path}")
    except subprocess.CalledProcessError:
        print(f"❌ Error normalizing: {file_path}")

SONG_LIST_FILE = 'songs.txt'
COOKIES_FILE = 'cookies.txt'

# Detect command-line argument
IS_FLAC = '--flac' in sys.argv

def download_song(song_name):
    title_container = {}

    def get_title_hook(d):
        if d['status'] == 'finished':
            title_container['filename'] = d['filename']

    codec = 'flac' if IS_FLAC else 'mp3'
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': '%(title)s.%(ext)s',
        'noplaylist': True,
        'progress_hooks': [get_title_hook],
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': codec,
        }],
        'ffmpeg_location': get_ffmpeg_path(),
        'cookiefile': COOKIES_FILE,
        'quiet': False
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            ydl.download([f"ytsearch:{song_name}"])
            output_ext = '.flac' if IS_FLAC else '.mp3'
            downloaded_path = title_container.get('filename')
            if downloaded_path:
                output_file = downloaded_path.rsplit('.', 1)[0] + output_ext
                normalize_audio(output_file, is_flac=IS_FLAC)
        except Exception as e:
            print(f"❌ Failed to download {song_name}: {e}")

def main():
    print(f"\n🔧 Output format: {'FLAC (lossless)' if IS_FLAC else 'MP3 (compressed)'}")
    with open(SONG_LIST_FILE, 'r', encoding='utf-8') as f:
        songs = [line.strip() for line in f if line.strip()]

    for song in songs:
        print(f"\n🎵 Downloading and normalizing: {song}")
        download_song(song)

if __name__ == '__main__':
    main()
    input("\nPresiona Enter para salir...")
