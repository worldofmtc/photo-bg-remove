# 🖼️ Arka Plan Kaldırıcı (Şeffaf / Renkli Arka Plan)

Bu Python aracı, seçtiğiniz bir resmin **arka planını kaldırır**.  
İki kullanım modu vardır:
- **Şeffaf çıktı (PNG)** — arka planı tamamen şeffaf bırakır.
- **Renk seçmeli çıktı (JPG/PNG)** — color picker ile arka plan rengini seçtirir.

---

## 🔧 Gereksinimler

- Python 3.9+ (Windows, macOS veya Linux)
- Kütüphaneler:
  - [rembg](https://github.com/danielgatis/rembg)
  - [Pillow](https://pillow.readthedocs.io/en/stable/)
  - tkinter (Python ile birlikte gelir)
  - onnxruntime (veya GPU için onnxruntime-gpu)

Kurulum:
```bash
python -m pip install --upgrade pip
pip install rembg pillow onnxruntime
# (İsteğe bağlı) NVIDIA GPU için:
# pip install onnxruntime-gpu
```

> Not: `onnxruntime` kurulmadıysa `ModuleNotFoundError: No module named 'onnxruntime'` hatası alırsınız.

---

## ▶️ Kullanım

### 1) Şeffaf PNG Çıktı
- Dosya: `bg-remove-transparent.py`
- Çalıştırma:
```bash
python bg-remove-transparent.py
```
- Adımlar: Dosya seçme penceresi açılır → resim seçilir → aynı klasöre
  ```
  <dosya_adı>_transparent.png
  ```
  kaydedilir (arka plan şeffaf).

### 2) Renk Seçmeli Çıktı
- Dosya: `bg-remove-color.py`
- Çalıştırma:
```bash
python bg-remove-color.py
```
- Adımlar: Önce resim seçilir → renk paleti açılır → seçilen renkle arka plan
  birleştirilip aynı klasöre
  ```
  <dosya_adı>_custom_bg.jpg
  ```
  kaydedilir.

> İpucu: Şeffaflık istiyorsanız **PNG** kullanın. **JPG** formatı şeffaflığı desteklemez.

---

## 📂 Örnek

- Girdi: `sample.jpg`
- Çıktılar:
  - `sample_transparent.png` (şeffaf)
  - `sample_custom_bg.jpg` (seçilen renkle düz arka plan)

---

## 🧩 Sık Sorunlar

- **`ModuleNotFoundError: No module named 'onnxruntime'`**  
  → `pip install onnxruntime` (veya GPU için `onnxruntime-gpu`).

- **Kenarlarda tırtık/halo**  
  → Daha iyi maske için `alpha_matting=True` ve `post_process_mask=True` ile ileri ayarlar kullanılabilir.

---

## 📜 Lisans

MIT