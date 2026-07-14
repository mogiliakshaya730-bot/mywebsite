from PIL import Image
import os

src_names = ["p1.jpeg","p3.jpeg","p4.jpeg"]
max_width = 1200
quality = 85

for name in src_names:
    src = os.path.join('images', name)
    if not os.path.exists(src):
        print(f"Missing {src}")
        continue
    img = Image.open(src)
    w,h = img.size
    if w > max_width:
        new_h = int(max_width * h / w)
        img = img.resize((max_width, new_h), Image.LANCZOS)
    dest_name = name.rsplit('.',1)[0] + '_opt.jpg'
    dest = os.path.join('images', dest_name)
    img.convert('RGB').save(dest, 'JPEG', quality=quality, optimize=True, progressive=True)
    print(f"Saved {dest}")
