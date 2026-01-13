import sys
from tkinter import Tk, filedialog
from PIL import Image
import numpy as np
from save import save_grayscale_image

# GUIウィンドウ非表示
root = Tk()
root.withdraw()

try:
    #画像選択ダイアログ
    img_path = filedialog.askopenfilename(
        title = "画像ファイルを選択",
        filetypes=[
            ("Image files", "*.png *.jpg *.jpeg *.gif *.webp *.bmp *.tiff *.svg"),
            ("All files", "*.*")
        ]
    )
    if not img_path:
        print("ファイルが選択されませんでした")
        sys.exit(0)
    #画像読み込み
    img = Image.open(img_path)
    print("画像を読み込みました")

    #白黒に変換
    gray_img = img.convert("L")
    #数値に変換
    pixels = np.array(gray_img)

    #ばらつきの標準偏差
    std = pixels.std()

    print(f"平均明度: {pixels.mean():.2f}")

    print("コントラストチェック結果")
    print("基準値: 60以上＝高、60未満30以上＝中、30未満＝低")
    if std >= 60:
        print(f"高コントラストです。 基準値: {std:.2f}")
    elif std >= 30:
        print(f"中コントラストです。 基準値: {std:.2f}")
    else:
        print(f"低コントラストです。 基準値: {std:.2f}")

    #------------------------------
    # カラーパレット抽出
    #------------------------------
    #透過を無視する
    rgb_img = img.convert("RGB")
    small_img = rgb_img.resize((100,100))

    #全ピクセル取得
    colors = small_img.getcolors(maxcolors=10000)
    #出現回数でソート
    colors.sort(reverse=True, key=lambda x: x[0])
    #軽量化
    top_colors = [color[1] for color in colors[:5]]
    #HEXで表示
    hex_colors = ["#%02x%02x%02x" % c for c in top_colors]
    print("上位5色")
    for h in hex_colors:
        print(h)

    #グレースケール保存
    save_answer = input("グレースケール画像を保存しますか？(y/n) >> ").strip().lower()
    if save_answer == "y":
        save_grayscale_image(gray_img)
    else:
        print("保存は行いませんでした")


except Exception as e:
    print("Error:画像ファイルが読み込めませんでした。")
    print(e)
    sys.exit(1)


print("終了")