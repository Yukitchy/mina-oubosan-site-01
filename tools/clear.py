# 正本(白地RGB)→ 外側の白だけ抜いた透過版。形・色は触らない（キャラの白い体は残す）
import sys
from PIL import Image, ImageDraw
def clear(src, dst):
    im = Image.open(src).convert('RGBA'); W, H = im.size
    m = Image.new('L', (W + 2, H + 2), 0); base = Image.new('RGB', (W + 2, H + 2), 'white'); base.paste(im.convert('RGB'), (1, 1))
    ImageDraw.floodfill(base, (0, 0), (255, 0, 255), thresh=40)  # 外側の白をマゼンタで塗る
    px, ip = base.load(), im.load()
    for y in range(H):
        for x in range(W):
            if px[x + 1, y + 1] == (255, 0, 255): ip[x, y] = (0, 0, 0, 0); continue
            # 外側に接する縁だけ白からの色抜きで半透明に（ギザ防止）
            if any(px[x + 1 + dx, y + 1 + dy] == (255, 0, 255) for dx, dy in ((1,0),(-1,0),(0,1),(0,-1))):
                r, g, b, _ = ip[x, y]; a = max(255 - r, 255 - g, 255 - b)
                if a < 8: ip[x, y] = (0, 0, 0, 0); continue
                k = a / 255; un = lambda c: max(0, min(255, round((c - 255 * (1 - k)) / k)))
                ip[x, y] = (un(r), un(g), un(b), a)
    im = im.crop(im.getchannel('A').getbbox()); im.save(dst); print(dst, im.size)
clear(sys.argv[1], sys.argv[2])
