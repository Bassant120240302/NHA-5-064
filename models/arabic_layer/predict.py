import os
import json
import re
import gdown
import numpy as np
import tensorflow as tf
from transformers import AutoTokenizer, TFAutoModel


# 1. Load saved configuration

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE_DIR, "model_config.json"), "r", encoding="utf-8") as f:
    config = json.load(f)

MODEL_NAME = config["model_name"]
MAX_LENGTH = config["max_length"]
THRESHOLD = config["threshold"]
ML_LABELS = config["labels"]


# 2. Load tokenizer

tokenizer = AutoTokenizer.from_pretrained(
    os.path.join(BASE_DIR, "tokenizer")
)


# 3. Clean Arabic text

def clean_arabic_text(text):
    text = str(text)

    # Remove Arabic diacritics
    text = re.sub(r'[\u064B-\u065F\u0670]', '', text)

    # Remove Tatweel
    text = text.replace('ـ', '')

    # Normalize Alef forms
    text = re.sub(r'[أإآ]', 'ا', text)

    # Normalize Alef Maqsura
    text = text.replace('ى', 'ي')

    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text).strip()

    return text


# 4. Build model architecture

base_model = TFAutoModel.from_pretrained(
    MODEL_NAME,
    from_pt=True
)

input_ids = tf.keras.Input(
    shape=(None,),
    dtype=tf.int32,
    name="input_ids"
)

attention_mask = tf.keras.Input(
    shape=(None,),
    dtype=tf.int32,
    name="attention_mask"
)

bert_outputs = base_model(
    input_ids=input_ids,
    attention_mask=attention_mask
)

cls_output = bert_outputs.last_hidden_state[:, 0, :]

x = tf.keras.layers.Dropout(0.2)(cls_output)

outputs = tf.keras.layers.Dense(
    len(ML_LABELS),
    activation="sigmoid",
    name="symptom_predictions"
)(x)

model = tf.keras.Model(
    inputs={
        "input_ids": input_ids,
        "attention_mask": attention_mask
    },
    outputs=outputs
)


# 5. Load trained weights

WEIGHTS_PATH = os.path.join(BASE_DIR, "marbert_weights.npz")
if not os.path.exists(WEIGHTS_PATH):
    gdown.download(id="10BPImTSADNjcRIRBPJd4uZU0KDArDEa1", output=WEIGHTS_PATH, quiet=False)

with np.load(WEIGHTS_PATH) as data:
    keys = sorted(data.files, key=lambda k: int(k.split("_")[-1])) if all(k.startswith("arr_") for k in data.files) else data.files
    model.set_weights([data[k] for k in keys])

print("MARBERT weights loaded successfully!")


# 6. Prediction function

def predict_symptoms_vector(text):

    # Clean Arabic text before tokenization
    text = clean_arabic_text(text)

    encoding = tokenizer(
        [text],
        padding="max_length",
        truncation=True,
        max_length=MAX_LENGTH,
        return_tensors="tf"
    )

    probabilities = model.predict(
        {
            "input_ids": encoding["input_ids"],
            "attention_mask": encoding["attention_mask"]
        },
        verbose=0
    )[0]

    binary_vector = (
        probabilities >= THRESHOLD
    ).astype(int)

    return binary_vector
