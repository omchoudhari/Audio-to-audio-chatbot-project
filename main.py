# main.py
import sounddevice as sd
import soundfile as sf
import uuid
import os
from asr import ASR
from nlp import NLP
from tts import TTS

RECORD_SECONDS = 4
SAMPLE_RATE = 16000
WAV_DIR = 'recordings'

os.makedirs(WAV_DIR, exist_ok=True)

asr = ASR()
nlp = NLP()
tts = TTS()

def record_audio(filename, duration=RECORD_SECONDS, fs=SAMPLE_RATE):
    print('Recording for', duration, 'seconds...')
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait()
    sf.write(filename, recording, fs)

if __name__ == '__main__':
    print('Audio-to-Audio Chatbot (press Ctrl+C to stop)')
    while True:
        try:
            fname = os.path.join(WAV_DIR, f'{uuid.uuid4().hex}.wav')
            record_audio(fname)
            text = asr.transcribe_wav(fname)
            print('User said:', text)
            intent = nlp.predict_intent(text)
            print('Predicted intent:', intent)
            reply = nlp.generate_reply(text)
            print('Bot reply:', reply)
            tts.speak(reply)
        except KeyboardInterrupt:
            print('Stopping...')
            break
        except Exception as e:
            print('Error:', e)
            tts.speak('Sorry, I had an error. Please try again.')
