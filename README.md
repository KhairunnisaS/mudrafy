# Prototype Flask — Klasifikasi Alfabet BISINDO

1. Buat folder `model/` di sini, lalu salin dari Drive (`Hasil_Training_BISINDO`):
   - `best_model_bisindo.keras`
   - `class_names.json`
2. Pasang paket: `pip install -r requirements.txt`
3. Jalankan: `python app.py`, lalu buka http://127.0.0.1:5000

Catatan: gunakan versi TensorFlow/Keras yang sama (atau lebih baru) dengan Colab saat training (TF 2.21).
Pra-proses dan normalisasi [-1, 1] ada di fungsi `preprocess()` dan identik dengan data_pipeline.py.
