import os
import math
from PIL import Image, ImageDraw, ImageFilter

def render_vector_monogram_png(size, is_dark=False):
    # Renderizamos a 4x supersampling para calidad ultra-cristalina sin bordes dentados
    scale = 4
    s = size * scale
    img = Image.new('RGBA', (s, s), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    def sc(val):
        return val * (s / 512.0)

    # Colores según modo
    if is_dark:
        frame_fill = (30, 41, 59, 255)       # Slate 800
        frame_stroke = (56, 189, 248, 160)   # Sky 400
        cyan_neon = (34, 211, 238, 255)      # Cyan 400
        cyan_glow = (0, 240, 255, 90)
        blue_neon = (96, 165, 250, 255)      # Blue 400
        blue_glow = (59, 130, 246, 90)
        chevron_fill = (251, 191, 36, 255)   # Amber 400
        chevron_stroke = (254, 240, 138, 220)
        highlight_color = (255, 255, 255, 140)
    else:
        frame_fill = (15, 36, 64, 255)       # Navy profundo
        frame_stroke = (56, 189, 248, 100)
        cyan_neon = (2, 132, 199, 255)       # Sky 600
        cyan_glow = (6, 182, 212, 70)
        blue_neon = (37, 99, 235, 255)       # Blue 600
        blue_glow = (29, 78, 216, 70)
        chevron_fill = (217, 119, 6, 255)    # Amber 600
        chevron_stroke = (253, 230, 138, 180)
        highlight_color = (255, 255, 255, 90)

    # 1. Cuerpo de la J (Pilar izquierdo y gancho curvo inferior)
    # Coordenadas escaladas
    # Gancho inferior curvo:
    # Dibujamos el pilar vertical de la J
    draw.rounded_rectangle(
        [sc(176), sc(138), sc(244), sc(326)],
        radius=int(sc(8)),
        fill=frame_fill,
        outline=frame_stroke,
        width=int(max(1, sc(2)))
    )

    # Gancho curvo de la J (arco inferior izquierdo)
    hook_pts = []
    # Centro del arco del gancho: (sc(174), sc(316)), radio ~sc(48)
    for deg in range(0, 185, 4):
        rad = math.radians(deg)
        hx = sc(174) + sc(46) * math.cos(rad)
        hy = sc(316) + sc(50) * math.sin(rad)
        hook_pts.append((hx, hy))
    if len(hook_pts) > 1:
        draw.line(hook_pts, fill=frame_fill, width=int(sc(44)))
        # Borde exterior del gancho
        outer_hook = [(sc(174) + sc(68)*math.cos(math.radians(d)), sc(316) + sc(72)*math.sin(math.radians(d))) for d in range(0, 185, 4)]
        draw.line(outer_hook, fill=frame_stroke, width=int(max(1, sc(2))))

    # 2. Cuerpo de la M
    # Pata diagonal y pilar central
    diag_pts = [
        (sc(244), sc(156)),
        (sc(280), sc(284)),
        (sc(298), sc(284)),
        (sc(334), sc(156)),
        (sc(356), sc(156)),
        (sc(310), sc(324)),
        (sc(268), sc(324)),
        (sc(220), sc(156))
    ]
    draw.polygon(diag_pts, fill=frame_fill, outline=frame_stroke)

    # Pilar derecho de la M
    draw.rounded_rectangle(
        [sc(344), sc(138), sc(412), sc(376)],
        radius=int(sc(8)),
        fill=frame_fill,
        outline=frame_stroke,
        width=int(max(1, sc(2)))
    )

    # 3. Chevron superior central
    chevron_pts = [
        (sc(289), sc(106)),
        (sc(325), sc(146)),
        (sc(309), sc(146)),
        (sc(289), sc(124)),
        (sc(269), sc(146)),
        (sc(253), sc(146))
    ]
    draw.polygon(chevron_pts, fill=chevron_fill, outline=chevron_stroke)

    # 4. Resplandores y Tubos de Neón
    # Resplandor cian para la J
    j_neon_pts = [
        (sc(210), sc(154)),
        (sc(210), sc(316))
    ]
    # Continuar arco de neón en el gancho J
    for deg in range(0, 185, 5):
        rad = math.radians(deg)
        hx = sc(174) + sc(34) * math.cos(rad)
        hy = sc(316) + sc(36) * math.sin(rad)
        j_neon_pts.append((hx, hy))

    draw.line(j_neon_pts, fill=cyan_glow, width=int(sc(16)))
    draw.line(j_neon_pts, fill=cyan_neon, width=int(sc(7)))

    # Resplandor azul cobalto para la M
    m_neon_diag = [
        (sc(248), sc(176)),
        (sc(289), sc(288)),
        (sc(330), sc(176))
    ]
    draw.line(m_neon_diag, fill=blue_glow, width=int(sc(16)))
    draw.line(m_neon_diag, fill=blue_neon, width=int(sc(7)))

    m_neon_right = [
        (sc(378), sc(164)),
        (sc(378), sc(360))
    ]
    draw.line(m_neon_right, fill=blue_glow, width=int(sc(16)))
    draw.line(m_neon_right, fill=blue_neon, width=int(sc(7)))

    # 5. Bisel de cristal superior (Highlight)
    draw.line([sc(184), sc(142), sc(236), sc(142)], fill=highlight_color, width=int(sc(3)))
    draw.line([sc(352), sc(142), sc(404), sc(142)], fill=highlight_color, width=int(sc(3)))

    # Downsampling con Lanczos para antialiasing de precisión
    final_img = img.resize((size, size), Image.Resampling.LANCZOS)
    return final_img

# Guardar los activos
render_vector_monogram_png(512, is_dark=False).save('mobile/public/justi-logo.png')
render_vector_monogram_png(512, is_dark=False).save('mobile/public/justi-login-logo.png')
render_vector_monogram_png(512, is_dark=False).save('mobile/public/justi-icon-512.png')
render_vector_monogram_png(192, is_dark=False).save('mobile/public/justi-icon-192.png')
render_vector_monogram_png(180, is_dark=False).save('mobile/public/justi-apple-touch-icon.png')

# Favicons
render_vector_monogram_png(32, is_dark=False).save('mobile/public/favicon-32x32.png')
logo_512 = render_vector_monogram_png(512, is_dark=False)
logo_512.save('mobile/public/favicon.ico', format='ICO', sizes=[(16, 16), (32, 32), (48, 48)])

print("Todos los PNGs generados desde geometría vectorial pura!")
