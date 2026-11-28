"""Prototype Flask: klasifikasi alfabet BISINDO (MobileNetV2).
Jalankan: python app.py  ->  buka http://127.0.0.1:5000
Taruh best_model_bisindo.keras dan class_names.json di folder 'model/'.
"""
import io, json, os
import numpy as np
from flask import Flask, jsonify, render_template, request
from PIL import Image, ImageOps, UnidentifiedImageError

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")
import tensorflow as tf

BASE = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE, "model", "best_model_bisindo.keras")
META_PATH = os.path.join(BASE, "model", "class_names.json")
ALLOWED_EXT = {".jpg", ".jpeg", ".png"}
MAX_BYTES = 8 * 1024 * 1024
IMG_SIZE = 224

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = MAX_BYTES

with open(META_PATH, encoding="utf-8") as f:
    META = json.load(f)
CLASS_NAMES = META["classes"]
MODEL = tf.keras.models.load_model(MODEL_PATH)


def preprocess(data: bytes) -> np.ndarray:
    """Sama persis dengan data_pipeline: EXIF-rotate, RGB, resize 224 (bilinear), [-1, 1]."""
    with Image.open(io.BytesIO(data)) as im:
        im.load()  # memaksa decode penuh agar berkas rusak/terpotong ketahuan
        im = ImageOps.exif_transpose(im).convert("RGB")
        im = im.resize((IMG_SIZE, IMG_SIZE), Image.BILINEAR)
        arr = np.asarray(im, dtype=np.float32)
    arr = tf.keras.applications.mobilenet_v2.preprocess_input(arr)
    return np.expand_dims(arr, 0)


@app.route("/")
def index():
    return render_template("index.html", experiment=META.get("deployed_model", "-"))


@app.route("/predict", methods=["POST"])
def predict():
    file = request.files.get("image")
    if file is None or file.filename == "":
        return jsonify(error="Belum ada berkas yang dipilih."), 400
    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in ALLOWED_EXT:
        return jsonify(error="Format tidak didukung. Unggah citra JPG atau PNG."), 400
    data = file.read()
    if not data:
        return jsonify(error="Berkas kosong."), 400
    try:
        x = preprocess(data)
    except (UnidentifiedImageError, OSError, ValueError):
        return jsonify(error="Berkas citra rusak atau tidak dapat dibaca."), 400

    probs = MODEL.predict(x, verbose=0)[0]
    top = np.argsort(probs)[::-1][:3]
    top3 = [{"huruf": CLASS_NAMES[i], "probabilitas": round(float(probs[i]), 4)} for i in top]
    return jsonify(prediksi=top3[0]["huruf"], top3=top3)


@app.errorhandler(413)
def too_large(_):
    return jsonify(error="Ukuran berkas terlalu besar (maksimal 8 MB)."), 413


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
