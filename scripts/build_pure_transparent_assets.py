import os
import base64
from PIL import Image, ImageFilter, ImageDraw

def build_pure_transparent_assets():
    source_path = 'C:/Users/glrd4/.gemini/antigravity/brain/8c74eee9-d5fa-4395-b6eb-ed9afbeb7141/.user_uploaded/media_1795904137720_4a0ec117.jpg'
    orig = Image.open(source_path)
    w, h = orig.size
    orig_pix = orig.load()

    print("1. Extrayendo con máxima pureza el monograma JM...")

    # Polígono ajustado estrictamente al monograma JM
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

    # Extraer píxeles del monograma eliminando todo rastro de cuadrícula
    jm_clean = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    jm_pix = jm_clean.load()

    for y in range(h):
        for x in range(w):
            if poly_pix[x, y] == 255:
                r, g, b = orig_pix[x, y]
                gx = int(x * 50 / 1024)
                gy = int(y * 50 / 1024)
                is_even = (gx + gy) % 2 == 0
                grid_val = 219.0 if is_even else 148.0
                
                sat = max(r, g, b) - min(r, g, b)
                diff = abs(r - grid_val)
                
                # Descartar píxeles de fondo gris
                is_bg = (sat <= 4 and diff <= 12)
                
                if not is_bg:
                    delta = grid_val - 183.5
                    if sat < 20:
                        nr = int(max(0, min(255, r - delta)))
                        ng = int(max(0, min(255, g - delta)))
                        nb = int(max(0, min(255, b - delta)))
                    else:
                        nr, ng, nb = r, g, b
                    jm_pix[x, y] = (nr, ng, nb, 255)

    # Suavizado fino de los bordes externos para evitar pixelado (antialiasing)
    alpha = jm_clean.split()[3]
    alpha_smooth = alpha.filter(ImageFilter.GaussianBlur(1.0))
    jm_clean.putalpha(alpha_smooth)

    # Recortar al bounding box exacto del monograma
    bbox = jm_clean.getbbox()
    cropped = jm_clean.crop(bbox)
    print(f"✓ Monograma recortado puro: {cropped.size} (Bounds: {bbox})")

    # Guardar copia recortada transparente
    cropped.save('apps/mobile/public/justi-logo-transparent.png')

    # Función para centrar el monograma en un lienzo cuadrado transparente
    def create_centered_icon(canvas_size, scale_ratio=0.88):
        canvas = Image.new('RGBA', (canvas_size, canvas_size), (0, 0, 0, 0))
        target_w = int(canvas_size * scale_ratio)
        aspect = cropped.size[1] / cropped.size[0]
        target_h = int(target_w * aspect)
        scaled = cropped.resize((target_w, target_h), Image.Resampling.LANCZOS)
        
        offset_x = (canvas_size - target_w) // 2
        offset_y = (canvas_size - target_h) // 2
        canvas.paste(scaled, (offset_x, offset_y), scaled)
        return canvas

    # 2. Generar logotipo principal en 512x512 transparente puro
    logo_512 = create_centered_icon(512, scale_ratio=0.90)
    logo_512.save('apps/mobile/public/justi-logo.png')
    logo_512.save('apps/mobile/public/justi-login-logo.png')
    logo_512.save('apps/mobile/public/justi-icon-512.png')
    print("✓ Guardados justi-logo.png, justi-login-logo.png, justi-icon-512.png (100% transparentes)")

    # 3. Generar iconos PWA normativos
    icon_192 = create_centered_icon(192, scale_ratio=0.90)
    icon_192.save('apps/mobile/public/justi-icon-192.png')
    print("✓ Guardado justi-icon-192.png (192x192 transparente)")

    icon_180 = create_centered_icon(180, scale_ratio=0.90)
    icon_180.save('apps/mobile/public/justi-apple-touch-icon.png')
    print("✓ Guardado justi-apple-touch-icon.png (180x180 transparente)")

    # 4. Generar favicons para pestañas web
    icon_32 = create_centered_icon(32, scale_ratio=0.92)
    icon_32.save('apps/mobile/public/favicon-32x32.png')

    icon_16 = create_centered_icon(16, scale_ratio=0.92)
    icon_48 = create_centered_icon(48, scale_ratio=0.92)
    logo_512.save('apps/mobile/public/favicon.ico', format='ICO', sizes=[(16, 16), (32, 32), (48, 48)])
    print("✓ Guardados favicon-32x32.png y favicon.ico (100% transparentes)")

    # 5. Generar SVG transparente puro embedding la imagen PNG en base64
    with open('apps/mobile/public/justi-logo.png', 'rb') as f:
        b64 = base64.b64encode(f.read()).decode('utf-8')

    svg_content = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="100%" height="100%" fill="none">
  <image href="data:image/png;base64,{b64}" width="512" height="512" />
</svg>'''

    with open('apps/mobile/public/justi-logo.svg', 'w', encoding='utf-8') as f:
        f.write(svg_content)
    print("✓ Guardado justi-logo.svg (SVG transparente puro)")

if __name__ == '__main__':
    build_pure_transparent_assets()
    print("¡TODOS LOS ACTIVOS TRANSPARENTES PUROS FUERON GENERADOS EXITOSAMENTE!")
