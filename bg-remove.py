from rembg import remove
from PIL import Image
from tkinter import Tk, filedialog, colorchooser
import os

# Tkinter pencereyi gizle
root = Tk()
root.withdraw()

# Dosya seçme penceresi aç
file_path = filedialog.askopenfilename(
    title="Bir resim seç",
    filetypes=[("Resimler", "*.jpg;*.jpeg;*.png;*.webp")]
)

if file_path:
    # Kullanıcıdan arka plan rengi seçmesini iste
    color = colorchooser.askcolor(title="Select backgorund color")
    if color[0] is None:  # Eğer iptal ederse varsayılan beyaz yap
        rgb = (255, 255, 255, 255)
    else:
        r, g, b = [int(c) for c in color[0]]
        rgb = (r, g, b, 255)

    # Girdi resmi oku
    inp = Image.open(file_path).convert("RGBA")
    fg = remove(inp)  # Arka planı şeffaf yap

    # Yeni arka plan oluştur
    w, h = fg.size
    bg = Image.new("RGBA", (w, h), rgb)
    bg.alpha_composite(fg)

    # Çıkış dosyası adı
    base = os.path.splitext(os.path.basename(file_path))[0]
    out_path = base + "_custom_bg.jpg"

    # Kaydet
    bg.convert("RGB").save(out_path, quality=95)
    print(f"✅ İşlem bitti: {out_path}")
else:
    print("⚠️ Resim seçilmedi!")
