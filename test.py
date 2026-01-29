import sounddevice as sd
import numpy as np

duration = 3
fs = 16000

print("Speak now...")
audio = sd.rec(int(duration * fs), samplerate=fs, channels=1)
sd.wait()
print("Captured", audio.shape)
import speech_recognition as sr
import numpy as np

r = sr.Recognizer()
audio_data = sr.AudioData(audio.tobytes(), 16000, 2)
print(r.recognize_google(audio_data))

