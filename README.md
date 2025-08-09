# 🎵 YouTube Music Downloader & Normalizer

This script downloads songs from YouTube using [yt-dlp](https://github.com/yt-dlp/yt-dlp), converts them to **MP3** or **FLAC**, and automatically **normalizes** them using [ffmpeg](https://ffmpeg.org/) with the `loudnorm` filter for consistent volume.

It is now **compatible with both a local `ffmpeg` folder and a system-installed `ffmpeg`** on your OS.

---

## ✨ Features

- 🔍 Automatically searches for songs on YouTube by name.
- 📥 Downloads in **MP3** (default) or **FLAC** (lossless high quality).
- 🎚 Automatic audio normalization with `loudnorm`.
- 📜 Song list configurable in `songs.txt`.
- 🍪 Support for `cookies.txt` (avoids restrictions and allows access to blocked content).
- ⚙ Works on **Windows**, **macOS**, and **Linux**.

## ⚙ Requirements

1. **Python 3.8+**
2. Install dependencies: 

```
pip install yt-dlp
```

Have ffmpeg available in one of these ways:

📦 In the ffmpeg/bin/ folder next to the script.

🌍 Installed globally on your system and accessible from the terminal.

## 📜 Usage

1. Add the song names to songs.txt (one per line):

```
Queen - Bohemian Rhapsody
Daft Punk - One More Time
```

2. Run the script:

MP3 (default):

```
python downloader.py
```

FLAC (lossless):

```
python downloader.py --flac
```

The script will:

- Search each song on YouTube.

- Download it in the chosen format.

- Normalize the volume with loudnorm.

- Save the final files in the current folder.

### I did this for my DJ girlfriend, feel free to fork/download this
