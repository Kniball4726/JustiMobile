import os
import math
import base64
from PIL import Image, ImageFilter, ImageDraw

def build_all_assets():
    source_path = 'C:/Users/glrd4/.gemini/antigravity/brain/8c74eee9-d5fa-4395-b6eb-ed9afbeb7141/.user_uploaded/media_1795899723568_f573279a.jpg'
    im = Image.open(source_path)
    w, h = im.size
    pix = im.load()

    print(f"1. Procesando imagen fuente ({w}x{h})...")

    # Paso 1: Nivelar y eliminar modulación del fondo de cuadrícula
    clean_transparent = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ct_pix = clean_transparent.load()

    cx, cy = 512, 501

    for y in range(h):
        for x in range(w):
            r, g, b = pix[x, y]
            gx = int(x * 50 / 1024)
            gy = int(y * 50 / 1024)
            is_even = (gx + gy) % 2 == 0
            grid_val = 219.0 if is_even else 148.0
            delta = grid_val - 183.5
            
            sat = max(r, g, b) - min(r, g, b)
            lum = 0.299*r + 0.587*g + 0.114*b
            dist = math.hypot(x - cx, y - cy)
            
            blue_excess = b - r
            green_excess = g - r
            
            # Criterios para aislar el emblema JM y los circuitos:
            is_central_metal = (dist < 320 and lum < 88 and sat < 25)
            is_central_reflection = (dist < 320 and lum > 215 and sat > 8)
            is_neon_or_circuit = (blue_excess > 16 or green_excess > 14) and (b > 65 or g > 65)
            is_node = (dist < 480 and sat > 20 and (b > 140 or g > 140))
            
            if is_central_metal or is_central_reflection or is_neon_or_circuit or is_node:
                if sat < 30:
                    nr = int(max(0, min(255, r - delta)))
                    ng = int(max(0, min(255, g - delta)))
                    nb = int(max(0, min(255, b - delta)))
                else:
                    nr, ng, nb = r, g, b
                ct_pix[x, y] = (nr, ng, nb, 255)

    # Filtrar píxeles aislados y suavizar bordes
    alpha_channel = clean_transparent.split()[3]
    alpha_filtered = alpha_channel.filter(ImageFilter.MedianFilter(3))
    clean_transparent.putalpha(alpha_filtered)

    # Guardar versión transparente cruda de alta resolución
    clean_transparent.save('apps/mobile/public/justi-logo-transparent.png')
    print("✓ Guardado mobile/public/justi-logo-transparent.png")

    # Paso 2: Crear Insignia Squircle Premium (512x512) para App Icon y Branding
    print("2. Generando insignia squircle para la marca JustiMobile...")
    size = 512
    badge = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(badge)

    # Base squircle con degradado profundo Tech Sapphire
    corner_r = 116
    draw.rounded_rectangle(
        [0, 0, size - 1, size - 1], 
        radius=corner_r, 
        fill=(9, 20, 38, 255), 
        outline=(56, 189, 248, 85), 
        width=3
    )

    # Resplandor radial de alta tecnología en el centro
    ambient_glow = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(ambient_glow)
    glow_draw.ellipse(
        [size//2 - 160, size//2 - 160, size//2 + 160, size//2 + 160], 
        fill=(0, 160, 255, 35)
    )
    ambient_glow = ambient_glow.filter(ImageFilter.GaussianBlur(32))
    badge.alpha_composite(ambient_glow)

    # Escalar el emblema limpio a 86% del tamaño del icono (margen seguro PWA)
    emblem_w = int(size * 0.86)
    emblem_resized = clean_transparent.resize((emblem_w, emblem_w), Image.Resampling.LANCZOS)
    offset = (size - emblem_w) // 2
    badge.alpha_composite(emblem_resized, (offset, offset))

    # Guardar como imagen principal PNG
    badge.save('apps/mobile/public/justi-logo.png')
    print("✓ Guardado mobile/public/justi-logo.png (512x512)")

    # Guardar iconos PWA en todas las resoluciones normativas
    badge.save('apps/mobile/public/justi-icon-512.png')
    print("✓ Guardado mobile/public/justi-icon-512.png (512x512)")

    icon_192 = badge.resize((192, 192), Image.Resampling.LANCZOS)
    icon_192.save('apps/mobile/public/justi-icon-192.png')
    print("✓ Guardado mobile/public/justi-icon-192.png (192x192)")

    icon_180 = badge.resize((180, 180), Image.Resampling.LANCZOS)
    icon_180.save('apps/mobile/public/justi-apple-touch-icon.png')
    print("✓ Guardado mobile/public/justi-apple-touch-icon.png (180x180)")

    # Favicon para la pestaña del navegador (32x32 y archivo multi-icono ICO)
    icon_32 = badge.resize((32, 32), Image.Resampling.LANCZOS)
    icon_32.save('apps/mobile/public/favicon-32x32.png')
    
    icon_16 = badge.resize((16, 16), Image.Resampling.LANCZOS)
    icon_48 = badge.resize((48, 48), Image.Resampling.LANCZOS)
    badge.save('apps/mobile/public/favicon.ico', format='ICO', sizes=[(16, 16), (32, 32), (48, 48)])
    print("✓ Guardado mobile/public/favicon.ico y favicon-32x32.png")

    # Paso 3: Generar SVG con el emblema vectorial/renderizado
    # Leemos la imagen PNG en base64 para incrustarla en el SVG oficial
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
    print("✓ Guardado mobile/public/justi-logo.svg (SVG oficial con el emblema incrustado)")

if __name__ == '__main__':
    build_all_assets()
    print("¡TODOS LOS ACTIVOS DE MARCA FUERON GENERADOS CON ÉXITO!")
