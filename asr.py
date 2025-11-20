# asr.py
import wave
import json
from vosk import Model, KaldiRecognizer

MODEL_PATH = r"C:\Users\Om Chaudhari\OneDrive\Desktop\new OJT\C\models\vosk-model-small-en-us-0.15"

class ASR:
    def __init__(self, model_path=MODEL_PATH):
        self.model = Model(model_path)

    def transcribe_wav(self, wav_path):
        wf = wave.open(wav_path, "rb")
        rec = KaldiRecognizer(self.model, wf.getframerate())
        rec.SetWords(True)
        results = []
        while True:
            data = wf.readframes(4000)
            if len(data) == 0:
                break
            if rec.AcceptWaveform(data):
                res = rec.Result()
                j = json.loads(res)
                results.append(j.get('text', ''))
        final = json.loads(rec.FinalResult())
        results.append(final.get('text', ''))
        return " ".join([r for r in results if r])
