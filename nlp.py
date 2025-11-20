# nlp.py
import os
from joblib import load
from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

INTENT_MODEL_PATH = "models/intent_model.pkl"

class NLP:
    def __init__(self, intent_model_path=INTENT_MODEL_PATH, lm_name='microsoft/DialoGPT-small'):
        # load intent model (joblib pipeline)
        if os.path.exists(intent_model_path):
            self.intent_pipe = load(intent_model_path)
        else:
            self.intent_pipe = None
        # load dialogue LM
        self.tokenizer = AutoTokenizer.from_pretrained(lm_name)
        self.model = AutoModelForCausalLM.from_pretrained(lm_name)

    def predict_intent(self, text):
        if self.intent_pipe is None:
            return 'unknown'
        return self.intent_pipe.predict([text])[0]

    def generate_reply(self, text, history_ids=None, max_length=200):
        # simple one-turn generation
        input_ids = self.tokenizer.encode(text + self.tokenizer.eos_token, return_tensors='pt')
        chat_history_ids = self.model.generate(input_ids, max_length=max_length, pad_token_id=self.tokenizer.eos_token_id)
        reply = self.tokenizer.decode(chat_history_ids[:, input_ids.shape[-1]:][0], skip_special_tokens=True)
        return reply
