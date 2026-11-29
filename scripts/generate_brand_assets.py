import math
from PIL import Image, ImageDraw

def get_svg_content():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="100%" height="100%">
  <defs>
    <!-- Fondo Gradiente Azul Zafiro / Deep Tech -->
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#091426" />
      <stop offset="45%" stop-color="#0F2752" />
      <stop offset="100%" stop-color="#050C17" />
    </linearGradient>

    <!-- Resplandor ambiental superior -->
    <radialGradient id="topGlow" cx="50%" cy="15%" r="60%">
      <stop offset="0%" stop-color="#38BDF8" stop-opacity="0.32" />
      <stop offset="60%" stop-color="#1D4ED8" stop-opacity="0.10" />
      <stop offset="100%" stop-color="#0F2752" stop-opacity="0" />
    </radialGradient>

    <!-- Gradiente Dorado Justi (Anillo orbital y NFC) -->
    <linearGradient id="goldGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FEF08A" />
      <stop offset="25%" stop-color="#FBBF24" />
      <stop offset="65%" stop-color="#F59E0B" />
      <stop offset="100%" stop-color="#B45309" />
    </linearGradient>

    <!-- Gradiente Cyan a Azul Real para el Isotipo J -->
    <linearGradient id="jGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#38BDF8" />
      <stop offset="40%" stop-color="#2563EB" />
      <stop offset="100%" stop-color="#1D4ED8" />
    </linearGradient>

    <!-- Gradiente para el gancho dinámico inferior -->
    <linearGradient id="hookGrad" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#0284C7" />
      <stop offset="60%" stop-color="#38BDF8" />
      <stop offset="100%" stop-color="#FBBF24" />
    </linearGradient>

    <!-- Filtros de sombra y resplandor -->
    <filter id="shadowFilter" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="14" stdDeviation="16" flood-color="#020611" flood-opacity="0.75" />
    </filter>
    <filter id="goldGlow" x="-30%" y="-30%" width="160%" height="160%">
      <feDropShadow dx="0" dy="0" stdDeviation="10" flood-color="#F59E0B" flood-opacity="0.6" />
    </filter>
  </defs>

  <!-- Contenedor Base Squircle Redondeado (Estilo App Icon Premium) -->
  <rect width="512" height="512" rx="116" fill="url(#bgGrad)" />
  <rect width="512" height="512" rx="116" fill="url(#topGlow)" />
  <rect x="4" y="4" width="504" height="504" rx="112" fill="none" stroke="#38BDF8" stroke-width="2.5" stroke-opacity="0.3" />

  <!-- Grupo Principal con Sombra de Elevación -->
  <g filter="url(#shadowFilter)">
    <!-- 1. Cuerpo de la Terminal Móvil / Smartphone POS -->
    <rect x="172" y="92" width="168" height="268" rx="34" fill="#0C1B36" stroke="#1E3E75" stroke-width="3" />
    
    <!-- Pantalla táctil interior -->
    <rect x="186" y="124" width="140" height="194" rx="20" fill="#060E1C" />

    <!-- Altavoz y cámara frontal superior -->
    <line x1="238" y1="108" x2="274" y2="108" stroke="#334E7A" stroke-width="4" stroke-linecap="round" />
    <circle cx="288" cy="108" r="2.5" fill="#38BDF8" opacity="0.6" />

    <!-- 2. Arco Trasero del Anillo Orbital Dorado Justi (Pasa por detrás del móvil) -->
    <path d="M 112 216 C 132 165, 362 125, 412 172" 
          fill="none" stroke="#92400E" stroke-width="7" stroke-linecap="round" opacity="0.55" />

    <!-- 3. Isotipo Monograma "J" (Cuerpo estilizado del flujo de cobro) -->
    <!-- Columna vertical de la J -->
    <path d="M 284 148 L 284 278 C 284 322, 252 350, 212 350 C 172 350, 146 322, 146 288 C 146 278, 155 269, 165 269 C 176 269, 184 278, 184 288 C 184 304, 194 316, 212 316 C 230 316, 246 302, 246 278 L 246 148 C 246 138, 254 130, 265 130 C 275 130, 284 138, 284 148 Z" 
          fill="url(#jGrad)" />

    <!-- Gancho dinámico de energía / checkmark ascendente -->
    <path d="M 156 282 C 156 326, 186 348, 216 348 C 252 348, 280 322, 280 280" 
          fill="none" stroke="url(#hookGrad)" stroke-width="6.5" stroke-linecap="round" />

    <!-- 4. Arco Frontal del Anillo Orbital Dorado Justi (Pasa majestuosamente por delante) -->
    <path d="M 412 172 C 432 192, 388 238, 302 262 C 220 284, 92 272, 112 216" 
          fill="none" stroke="url(#goldGrad)" stroke-width="9.5" stroke-linecap="round" filter="url(#goldGlow)" />

    <!-- 5. Ondas Contactless / NFC Superiores (Cobro Móvil Inmediato) -->
    <path d="M 302 108 C 322 108, 338 118, 348 132" fill="none" stroke="url(#goldGrad)" stroke-width="5" stroke-linecap="round" />
    <path d="M 320 92 C 348 92, 370 106, 384 126" fill="none" stroke="url(#goldGrad)" stroke-width="5" stroke-linecap="round" opacity="0.85" />
    <path d="M 338 76 C 374 76, 402 94, 418 120" fill="none" stroke="url(#goldGrad)" stroke-width="5" stroke-linecap="round" opacity="0.6" />

    <!-- 6. Ranura para Tarjeta con Chip / Indicador LED de Pago en la base del POS -->
    <rect x="234" y="328" width="44" height="6" rx="3" fill="url(#goldGrad)" />
    <circle cx="256" cy="392" r="5" fill="#38BDF8" opacity="0.85" />
  </g>

  <!-- 7. Identidad Tipográfica de Marca JustiMobile -->
  <text x="256" y="442" 
        text-anchor="middle" 
        font-family="system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" 
        font-size="28" 
        font-weight="900" 
        letter-spacing="5" 
        fill="#FFFFFF">
    JUSTI<tspan fill="#38BDF8">MOBILE</tspan>
  </text>
  <text x="256" y="468" 
        text-anchor="middle" 
        font-family="system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" 
        font-size="11.5" 
        font-weight="700" 
        letter-spacing="4" 
        fill="#F59E0B">
    SISTEMA POS &amp; CRM
  </text>
</svg>'''

def draw_icon_pillow(size):
    # Genera el icono rasterizado con Pillow a 4x supersampling para calidad ultra-cristalina
    scale = 4
    s = size * scale
    
    img = Image.new('RGBA', (s, s), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # 1. Fondo squircle
    # radio de curvatura relativo
    r = int(116 * (s / 512.0))
    
    # Dibujar squircle con degradado aproximado
    # Base navy: (9, 20, 38) a (15, 39, 82)
    draw.rounded_rectangle([0, 0, s - 1, s - 1], radius=r, fill=(15, 39, 82, 255), outline=(56, 189, 248, 80), width=int(max(1, 2.5 * (s / 512.0))))
    
    # Resplandor radial superior
    glow_r = int(180 * (s / 512.0))
    glow_cx, glow_cy = s // 2, int(80 * (s / 512.0))
    draw.ellipse([glow_cx - glow_r, glow_cy - glow_r, glow_cx + glow_r, glow_cy + glow_r], fill=(56, 189, 248, 35))

    def sc(val):
        return val * (s / 512.0)

    # 2. Terminal POS base
    pos_x1, pos_y1 = sc(172), sc(92)
    pos_x2, pos_y2 = sc(172 + 168), sc(92 + 268)
    draw.rounded_rectangle([pos_x1, pos_y1, pos_x2, pos_y2], radius=int(sc(34)), fill=(12, 27, 54, 255), outline=(30, 62, 117, 255), width=int(max(1, sc(3))))

    # Pantalla táctil
    screen_x1, screen_y1 = sc(186), sc(124)
    screen_x2, screen_y2 = sc(186 + 140), sc(124 + 194)
    draw.rounded_rectangle([screen_x1, screen_y1, screen_x2, screen_y2], radius=int(sc(20)), fill=(6, 14, 28, 255))

    # Altavoz
    draw.line([sc(238), sc(108), sc(274), sc(108)], fill=(51, 78, 122, 255), width=int(max(1, sc(4))))
    draw.ellipse([sc(286), sc(106), sc(290), sc(110)], fill=(56, 189, 248, 180))

    # 3. Anillo orbital dorado Justi (trasero)
    # Tilted ellipse math
    # cx=256, cy=220, rx=150, ry=54 rotated -18 deg
    ang_rad = math.radians(-18)
    cos_a, sin_a = math.cos(ang_rad), math.sin(ang_rad)
    cx, cy = sc(256), sc(220)
    rx, ry = sc(150), sc(54)

    back_pts = []
    for deg in range(10, 175, 3):
        rad = math.radians(deg)
        ex = rx * math.cos(rad)
        ey = ry * math.sin(rad)
        px = cx + (ex * cos_a - ey * sin_a)
        py = cy + (ex * sin_a + ey * cos_a)
        back_pts.append((px, py))
    if len(back_pts) > 1:
        draw.line(back_pts, fill=(146, 64, 14, 160), width=int(max(1, sc(7))))

    # 4. Isotipo Monograma "J"
    # Vertical stem
    stem_x1, stem_y1 = sc(246), sc(130)
    stem_x2, stem_y2 = sc(284), sc(278)
    draw.rounded_rectangle([stem_x1, stem_y1, stem_x2, stem_y2], radius=int(sc(18)), fill=(37, 99, 235, 255))

    # J hook
    hook_pts = []
    # from (265, 278) down through (212, 336) up to (165, 288)
    for deg in range(0, 185, 5):
        rad = math.radians(deg)
        hx = sc(214) + sc(50) * math.cos(rad)
        hy = sc(288) + sc(46) * math.sin(rad)
        hook_pts.append((hx, hy))
    if len(hook_pts) > 1:
        draw.line(hook_pts, fill=(56, 189, 248, 255), width=int(max(1, sc(32))))
        # Golden/Cyan inner energy line
        draw.line(hook_pts, fill=(251, 191, 36, 255), width=int(max(1, sc(7))))

    # 5. Anillo orbital dorado Justi (frontal)
    front_pts = []
    for deg in range(175, 370, 3):
        rad = math.radians(deg)
        ex = rx * math.cos(rad)
        ey = ry * math.sin(rad)
        px = cx + (ex * cos_a - ey * sin_a)
        py = cy + (ex * sin_a + ey * cos_a)
        front_pts.append((px, py))
    if len(front_pts) > 1:
        # Gold glow aura
        draw.line(front_pts, fill=(245, 158, 11, 80), width=int(max(1, sc(16))))
        # Main gold ring
        draw.line(front_pts, fill=(251, 191, 36, 255), width=int(max(1, sc(10))))
        # Inner highlight
        draw.line(front_pts, fill=(254, 240, 138, 220), width=int(max(1, sc(4))))

    # 6. Ondas Contactless NFC
    nfc_cx, nfc_cy = sc(290), sc(125)
    for radius_val, alpha, w in [(sc(35), 255, sc(5)), (sc(55), 200, sc(5)), (sc(75), 140, sc(5))]:
        arc_pts = []
        for deg in range(-80, -20, 5):
            rad = math.radians(deg)
            ax = nfc_cx + radius_val * math.cos(rad)
            ay = nfc_cy + radius_val * math.sin(rad)
            arc_pts.append((ax, ay))
        if len(arc_pts) > 1:
            draw.line(arc_pts, fill=(245, 158, 11, alpha), width=int(max(1, w)))

    # 7. Chip card slot & home dot
    slot_x1, slot_y1 = sc(234), sc(328)
    slot_x2, slot_y2 = sc(278), sc(334)
    draw.rounded_rectangle([slot_x1, slot_y1, slot_x2, slot_y2], radius=int(sc(3)), fill=(245, 158, 11, 255))
    dot_r = sc(4)
    draw.ellipse([sc(256) - dot_r, sc(386) - dot_r, sc(256) + dot_r, sc(386) + dot_r], fill=(56, 189, 248, 200))

    # Downsample con LANCZOS para máxima nitidez
    return img.resize((size, size), Image.Resampling.LANCZOS)

if __name__ == '__main__':
    # 1. Guardar el SVG oficial
    svg_str = get_svg_content()
    with open('apps/mobile/public/justi-logo.svg', 'w', encoding='utf-8') as f:
        f.write(svg_str)
    print("Guardado mobile/public/justi-logo.svg exitosamente!")

    # 2. Generar iconos PWA en alta fidelidad
    draw_icon_pillow(512).save('apps/mobile/public/justi-icon-512.png')
    print("Guardado mobile/public/justi-icon-512.png (512x512)")

    draw_icon_pillow(192).save('apps/mobile/public/justi-icon-192.png')
    print("Guardado mobile/public/justi-icon-192.png (192x192)")

    draw_icon_pillow(180).save('apps/mobile/public/justi-apple-touch-icon.png')
    print("Guardado mobile/public/justi-apple-touch-icon.png (180x180)")

    print("TODOS LOS RECURSOS DE MARCA JUSTIMOBILE FUERON GENERADOS CORRECTAMENTE")
