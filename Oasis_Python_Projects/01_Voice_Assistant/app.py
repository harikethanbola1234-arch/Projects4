import datetime
import logging
import os
from pathlib import Path
import webbrowser
import pyautogui

try:
    import speech_recognition as sr
    SR_AVAILABLE = True
except Exception:
    SR_AVAILABLE = False

from gtts import gTTS
import pygame

from config import DEFAULT_URLS, MUSIC_DIR

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
log = logging.getLogger("voice_assistant")

def speak(text: str):
    log.info(f"TTS: {text}")
    tts = gTTS(text)
    tts.save("temp.mp3")
    pygame.mixer.init()
    pygame.mixer.music.load("temp.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.wait(100)
    pygame.mixer.music.unload()
    os.remove("temp.mp3")

def listen() -> str:
    if not SR_AVAILABLE:
        return input("SR unavailable. Type command: ").strip().lower()

    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening…")
        r.adjust_for_ambient_noise(source, duration=0.4)
        audio = r.listen(source, phrase_time_limit=5)
    try:
        cmd = r.recognize_google(audio)
        print(f"You said: {cmd}")
        return cmd.lower()
    except Exception:
        # fallback to manual
        return input("Didn't catch that. Type command: ").strip().lower()
    
def take_screenshot():
    now = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"screenshot_{now}.png"
    path = Path.cwd() / filename

    screenshot = pyautogui.screenshot()
    screenshot.save(path)

    speak("Screenshot taken")
    log.info(f"Saved screenshot at {path}")

def handle_command(cmd: str) -> bool:
    if "time" in cmd:
        now = datetime.datetime.now().strftime("%H:%M:%S")
        speak(f"The current time is {now}")
    elif "open youtube" in cmd or "youtube" in cmd:
        webbrowser.open(DEFAULT_URLS["youtube"])
        speak("Opening YouTube")
    elif "open google" in cmd or "google" in cmd:
        webbrowser.open(DEFAULT_URLS["google"])
        speak("Opening Google")
    elif "play music" in cmd:
        if MUSIC_DIR.exists():
            songs = [p for p in MUSIC_DIR.iterdir() if p.is_file()]
            if songs:
                path = str(songs[0])
                log.info(f"Playing {path}")
                if os.name == "nt":
                    os.startfile(path)  # type: ignore
                elif os.name == "posix":
                    os.system(f'xdg-open "{path}"')
                else:
                    webbrowser.open(Path(path).as_uri())
                speak("Playing music")
            else:
                speak("No music files found.")
        else:
            speak("Music directory does not exist.")
    elif "screenshot" in cmd or "screen shot" in cmd:
        take_screenshot()

    elif "exit" in cmd or "quit" in cmd or "bye" in cmd:
        speak("Goodbye!")
        return False
    else:
        speak("Sorry, I can do time, open sites, play music, or exit.")
    return True

def main():
    speak("Hello, I am your voice assistant. How can I help you?")
    running = True
    while running:
        cmd = listen()
        running = handle_command(cmd)

if __name__ == "__main__":
    main()
