"""Troca o ícone e a tela de abertura padrão do Capacitor pelos do Treino da Mamãe."""
import glob, os, shutil
from PIL import Image

RES = 'android/app/src/main/res'
src = Image.open('scripts/icon-android.png').convert('RGB')
bg = src.getpixel((2, 2))

sizes = {'mdpi': 48, 'hdpi': 72, 'xhdpi': 96, 'xxhdpi': 144, 'xxxhdpi': 192}
for dpi, px in sizes.items():
    folder = f'{RES}/mipmap-{dpi}'
    os.makedirs(folder, exist_ok=True)
    img = src.resize((px, px), Image.LANCZOS)
    for name in ('ic_launcher.png', 'ic_launcher_round.png'):
        img.save(f'{folder}/{name}')
    fg = f'{folder}/ic_launcher_foreground.png'
    if os.path.exists(fg):
        os.remove(fg)
shutil.rmtree(f'{RES}/mipmap-anydpi-v26', ignore_errors=True)

# Tela de abertura: fundo escuro com o ícone no centro.
for path in glob.glob(f'{RES}/drawable*/splash.png'):
    w, h = Image.open(path).size
    canvas = Image.new('RGB', (w, h), bg)
    side = int(min(w, h) * 0.45)
    logo = src.resize((side, side), Image.LANCZOS)
    canvas.paste(logo, ((w - side) // 2, (h - side) // 2))
    canvas.save(path)
print('ícones e tela de abertura atualizados')
