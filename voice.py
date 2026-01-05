import speech_recognition as sr

r = sr.Recognizer()

def transcribe_audio_file(path):
    with sr.AudioFile(path) as src:
        audio = r.record(src)
    try:
        return r.recognize_google(audio)
    except Exception:
        return ''
