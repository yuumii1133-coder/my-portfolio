from tkinter import Tk, filedialog
from PIL import Image

def save_grayscale_image(gray_img):
    save_root = Tk()
    save_root.withdraw()

    save_path = filedialog.asksaveasfilename(
        parent=save_root,
        title="グレースケール画像を保存",
        defaultextension=".png",
        filetypes=[
            ("PNG files", "*.png"),
            ("JPEG files", ".*jpg;*.jpeg"),
            ("All files", "*.*")
        ]
    )
    save_root.destroy()

    if save_path:
        gray_img.save(save_path)
        print(f"保存しました: {save_path}")
    else:
        print("保存がキャンセルされました")