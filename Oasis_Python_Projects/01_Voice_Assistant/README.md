# Voice Assistant

A minimal voice assistant with **offline text-to-speech** and optional **speech recognition**.
- TTS: `pyttsx3` (offline)
- Speech recognition: `speechrecognition` + `pyaudio` (optional, graceful fallback to text input)
- Commands: time, open URLs, play a local music file, system exit.

## Setup
```bash
pip install -r requirements.txt
```

On Windows, install `PyAudio` wheel from official sources if needed.
On Linux/macOS, ensure PortAudio is installed (`brew install portaudio` or `apt install portaudio19-dev`).

## Run
```bash
python app.py
```

## Notes
- If microphone isn't available or SR fails, the app automatically switches to **text command mode**.
- Configure default URLs and music folder in `config.py`.
