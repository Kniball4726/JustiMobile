import os
import math
import base64
from PIL import Image, ImageFilter, ImageDraw

def generate_pure_jm_assets():
    source_path = 'C:/Users/glrd4/.gemini/antigravity/brain/8c74eee9-d5fa-4395-b6eb-ed9afbeb7141/.user_uploaded/media_1795899723568_f573279a.jpg'
    im = Image.open(source_path)
    w, h = im.size
    orig_pix = im.load()

    print("1. Extrayendo exclusivamente el monograma JM...")

    # Polígono exacto que delimita el monograma JM (sin circuitos ni cables exteriores)
    poly_mask = Image.new('L', (w, h), 0)
    draw_poly = ImageDraw.Draw(poly_mask)

    polygon_outer = [
        (186, 542), # Punta gancho J
        (186, 600), # Gancho J exterior izquierdo
        (240, 678), # Curva inferior J
        (340, 688), # Base inferior J
        (620, 688), # Base pata central M
        (742, 682), # Base pata derecha M
        (736, 520), # Borde exterior derecho M
        (690, 256), # Pico superior derecho M
        (660, 264), # Interior pico derecho
        (548, 355), # Base derecha chevron
        (512, 274), # Vértice superior chevron
        (476, 355), # Base izquierda chevron
        (364, 264), # Interior pico izquierdo M
        (340, 256), # Pico superior izquierdo M/J
        (334, 520), # Columna izquierda J
        (280, 520), # Corte interior gancho J
        (240, 535), # Interior gancho J
        (186, 542), # Cierre
    ]
    draw_poly.polygon(polygon_outer, fill=255)
    poly_pix = poly_mask.load()

    # Imagen transparente del monograma puro
    jm_isolated = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    jm_pix = jm_isolated.load()

    for y in range(h):
        for x in range(w):
            if poly_pix[x, y] == 255:
                r, g, b = orig_pix[x, y]
                gx = int(x * 50 / 1024)
                gy = int(y * 50 / 1024)
                is_even = (gx + gy) % 2 == 0
                grid_val = 219.0 if is_even else 148.0
                delta = grid_val - 183.5
                
                sat = max(r, g, b) - min(r, g, b)
                diff = abs(r - grid_val)
                
                # Excluir la cuadrícula de fondo transparente
                if not (sat <= 4 and diff <= 14):
                    if sat < 25:
                        nr = int(max(0, min(255, r - delta)))
                        ng = int(max(0, min(255, g - delta)))
                        nb = int(max(0, min(255, b - delta)))
                    else:
                        nr, ng, nb = r, g, b
                    jm_pix[x, y] = (nr, ng, nb, 255)

    # Suavizado fino de bordes
    alpha = jm_isolated.split()[3]
    alpha_smooth = alpha.filter(ImageFilter.GaussianBlur(0.8))
    jm_isolated.putalpha(alpha_smooth)

    # Recortar al bounding box del monograma
    bbox = jm_isolated.getbbox()
    jm_crop = jm_isolated.crop(bbox)
    print(f"✓ Monograma recortado con tamaño: {jm_crop.size} (Bounds: {bbox})")

    # Guardar versión transparente recortada pura
    jm_crop.save('apps/mobile/public/justi-logo-transparent.png')

    # 2. Generar Insignia Squircle Oficial (512x512) para App Icon y Branding
    print("2. Generando insignia squircle oficial con el monograma JM...")
    size = 512
    badge = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw_badge = ImageDraw.Draw(badge)

    # Base squircle premium (degradado Tech Navy)
    corner_r = 116
    draw_badge.rounded_rectangle(
        [0, 0, size - 1, size - 1], 
        radius=corner_r, 
        fill=(9, 20, 38, 255), 
        outline=(56, 189, 248, 90), 
        width=3
    )

    # Resplandor radial de alta tecnología en el centro
    ambient_glow = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(ambient_glow)
    glow_draw.ellipse(
        [size//2 - 170, size//2 - 170, size//2 + 170, size//2 + 170], 
        fill=(0, 160, 255, 38)
    )
    ambient_glow = ambient_glow.filter(ImageFilter.GaussianBlur(35))
    badge.alpha_composite(ambient_glow)

    # Escalar el monograma JM para que ocupe el área central óptima (ancho ~420px)
    target_w = 420
    aspect = jm_crop.size[1] / jm_crop.size[0]
    target_h = int(target_w * aspect)
    jm_scaled = jm_crop.resize((target_w, target_h), Image.Resampling.LANCZOS)

    pos_x = (size - target_w) // 2
    pos_y = (size - target_h) // 2
    badge.alpha_composite(jm_scaled, (pos_x, pos_y))

    # Guardar activo principal PNG (512x512)
    badge.save('apps/mobile/public/justi-logo.png')
    print("✓ Guardado mobile/public/justi-logo.png (512x512)")

    # 3. Guardar iconos de aplicación PWA para instalación
    badge.save('apps/mobile/public/justi-icon-512.png')
    print("✓ Guardado mobile/public/justi-icon-512.png (512x512)")

    icon_192 = badge.resize((192, 192), Image.Resampling.LANCZOS)
    icon_192.save('apps/mobile/public/justi-icon-192.png')
    print("✓ Guardado mobile/public/justi-icon-192.png (192x192)")

    icon_180 = badge.resize((180, 180), Image.Resampling.LANCZOS)
    icon_180.save('apps/mobile/public/justi-apple-touch-icon.png')
    print("✓ Guardado mobile/public/justi-apple-touch-icon.png (180x180)")

    # 4. Guardar favicons para pestañas del navegador
    icon_32 = badge.resize((32, 32), Image.Resampling.LANCZOS)
    icon_32.save('apps/mobile/public/favicon-32x32.png')
    badge.save('apps/mobile/public/favicon.ico', format='ICO', sizes=[(16, 16), (32, 32), (48, 48)])
    print("✓ Guardado mobile/public/favicon.ico y favicon-32x32.png")

    # 5. Generar SVG oficial con el monograma puro
    with open('apps/mobile/public/justi-logo.png', 'rb') as img_f:
        b64_png = base64.b64encode(img_f.read()).decode('utf-8')

    svg_content = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="100%" height="100%">
  <defs>
    <clipPath id="squircleClip">
      <rect width="512" height="512" rx="116" />
    </clipPath>
  </defs>
  <image href="data:image/png;base64,{b64_png}" width="512" height="512" clip-path="url(#squircleClip)" />
</svg>'''

    with open('apps/mobile/public/justi-logo.svg', 'w', encoding='utf-8') as f:
        f.write(svg_content)
    print("✓ Guardado mobile/public/justi-logo.svg (SVG oficial)")

if __name__ == '__main__':
    generate_pure_jm_assets()
    print("¡TODOS LOS ACTIVOS CON SOLO EL MONOGRAMA JM FUERON GENERADOS CORRECTAMENTE!")
