import sys
from pathlib import Path
from tkinter import Tk, filedialog
from PIL import Image, ImageOps
from huggingface_hub import snapshot_download

# Load model from Hugging Face
model_dir = snapshot_download(
    repo_id="mrsindhunugroho/dipa2026_imageretouch_nafnet_2026281164",
    local_dir="nafnet_model",
    ignore_patterns=["*.pt"]
)

sys.path.insert(0, model_dir)

from retouch import load_retouch

retouch = load_retouch(compiled=False)

# Select a photo
root = Tk()
root.withdraw()

filename = filedialog.askopenfilename(
    title="Select your photo",
    filetypes=[("Images", "*.jpg *.jpeg *.png *.webp")]
)

root.destroy()

if filename:
    image = ImageOps.exif_transpose(
        Image.open(filename)
    ).convert("RGB")

    result = retouch(image)

    output = Path(filename).with_name(
        "retouched_" + Path(filename).stem + ".png"
    )

    result.save(output)

    # Display before and after
    w, h = image.size
    comparison = Image.new("RGB", (w * 2, h))
    comparison.paste(image, (0, 0))
    comparison.paste(result, (w, 0))
    comparison.thumbnail((1400, 800))
    comparison.show()

    print("Saved:", output)