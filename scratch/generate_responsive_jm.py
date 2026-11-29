import os
from PIL import Image

def generate_responsive_svg():
    svg_code = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="100%" height="100%" fill="none">
  <defs>
    <!-- Gradientes Modo Claro -->
    <linearGradient id="lightFrameJ" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#1B4D7E" />
      <stop offset="50%" stop-color="#0F2D52" />
      <stop offset="100%" stop-color="#071930" />
    </linearGradient>
    <linearGradient id="lightFrameM" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#1E3E6B" />
      <stop offset="50%" stop-color="#102542" />
      <stop offset="100%" stop-color="#081426" />
    </linearGradient>
    <linearGradient id="lightNeonCyan" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0284C7" />
      <stop offset="50%" stop-color="#06B6D4" />
      <stop offset="100%" stop-color="#0284C7" />
    </linearGradient>
    <linearGradient id="lightNeonBlue" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#2563EB" />
      <stop offset="60%" stop-color="#1D4ED8" />
      <stop offset="100%" stop-color="#1E40AF" />
    </linearGradient>
    <linearGradient id="lightGold" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#F59E0B" />
      <stop offset="50%" stop-color="#D97706" />
      <stop offset="100%" stop-color="#B45309" />
    </linearGradient>

    <!-- Gradientes Modo Oscuro -->
    <linearGradient id="darkFrameJ" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#334155" />
      <stop offset="50%" stop-color="#1E293B" />
      <stop offset="100%" stop-color="#0F172A" />
    </linearGradient>
    <linearGradient id="darkFrameM" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#334155" />
      <stop offset="50%" stop-color="#1E293B" />
      <stop offset="100%" stop-color="#0F172A" />
    </linearGradient>
    <linearGradient id="darkNeonCyan" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#38BDF8" />
      <stop offset="50%" stop-color="#22D3EE" />
      <stop offset="100%" stop-color="#00F0FF" />
    </linearGradient>
    <linearGradient id="darkNeonBlue" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#60A5FA" />
      <stop offset="50%" stop-color="#3B82F6" />
      <stop offset="100%" stop-color="#2563EB" />
    </linearGradient>
    <linearGradient id="darkGold" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FDE047" />
      <stop offset="50%" stop-color="#FBBF24" />
      <stop offset="100%" stop-color="#F59E0B" />
    </linearGradient>

    <!-- Filtros de Resplandor Neon -->
    <filter id="neonGlowCyan" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="0" stdDeviation="6" flood-color="#00E5FF" flood-opacity="0.65" />
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#00B0FF" flood-opacity="0.8" />
    </filter>
    <filter id="neonGlowBlue" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="0" stdDeviation="6" flood-color="#3B82F6" flood-opacity="0.65" />
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#1D4ED8" flood-opacity="0.8" />
    </filter>
    <filter id="goldGlow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="0" stdDeviation="5" flood-color="#F59E0B" flood-opacity="0.7" />
    </filter>
    <filter id="softShadow" x="-10%" y="-10%" width="120%" height="120%">
      <feDropShadow dx="0" dy="8" stdDeviation="10" flood-color="#000000" flood-opacity="0.45" />
    </filter>

    <style>
      .jm-frame-j { fill: url(#lightFrameJ); stroke: #38BDF8; stroke-width: 1.5; stroke-opacity: 0.4; }
      .jm-frame-m { fill: url(#lightFrameM); stroke: #60A5FA; stroke-width: 1.5; stroke-opacity: 0.4; }
      .jm-neon-cyan { stroke: url(#lightNeonCyan); filter: url(#neonGlowCyan); }
      .jm-neon-blue { stroke: url(#lightNeonBlue); filter: url(#neonGlowBlue); }
      .jm-chevron { fill: url(#lightGold); stroke: #FEF08A; stroke-width: 1.5; stroke-opacity: 0.6; filter: url(#goldGlow); }
      .jm-bevel-highlight { stroke: #FFFFFF; stroke-opacity: 0.35; }

      @media (prefers-color-scheme: dark) {
        .jm-frame-j { fill: url(#darkFrameJ); stroke: #38BDF8; stroke-width: 2; stroke-opacity: 0.7; }
        .jm-frame-m { fill: url(#darkFrameM); stroke: #60A5FA; stroke-width: 2; stroke-opacity: 0.7; }
        .jm-neon-cyan { stroke: url(#darkNeonCyan); filter: url(#neonGlowCyan); }
        .jm-neon-blue { stroke: url(#darkNeonBlue); filter: url(#neonGlowBlue); }
        .jm-chevron { fill: url(#darkGold); stroke: #FFFBEB; stroke-width: 2; stroke-opacity: 0.9; filter: url(#goldGlow); }
        .jm-bevel-highlight { stroke: #FFFFFF; stroke-opacity: 0.6; }
      }

      :root.dark .jm-frame-j, html.dark .jm-frame-j { fill: url(#darkFrameJ); stroke: #38BDF8; stroke-width: 2; stroke-opacity: 0.7; }
      :root.dark .jm-frame-m, html.dark .jm-frame-m { fill: url(#darkFrameM); stroke: #60A5FA; stroke-width: 2; stroke-opacity: 0.7; }
      :root.dark .jm-neon-cyan, html.dark .jm-neon-cyan { stroke: url(#darkNeonCyan); filter: url(#neonGlowCyan); }
      :root.dark .jm-neon-blue, html.dark .jm-neon-blue { stroke: url(#darkNeonBlue); filter: url(#neonGlowBlue); }
      :root.dark .jm-chevron, html.dark .jm-chevron { fill: url(#darkGold); stroke: #FFFBEB; stroke-width: 2; stroke-opacity: 0.9; filter: url(#goldGlow); }
      :root.dark .jm-bevel-highlight, html.dark .jm-bevel-highlight { stroke: #FFFFFF; stroke-opacity: 0.6; }
    </style>
  </defs>

  <!-- Grupo Principal Monograma JM con elevación tridimensional -->
  <g filter="url(#softShadow)">
    <!-- 1. Estructura Biselada de la J (Pilar izquierdo y gancho curvo inferior) -->
    <!-- Cuerpo base de la J -->
    <path class="jm-frame-j" 
          d="M 148 116 C 148 116, 196 116, 206 132 C 210 138, 210 300, 210 326 C 210 376, 172 404, 126 404 C 80 404, 52 372, 52 334 C 52 322, 62 312, 74 312 C 86 312, 96 322, 96 334 C 96 352, 108 368, 126 368 C 148 368, 166 350, 166 326 L 166 142 C 166 128, 158 120, 148 116 Z" />

    <!-- 2. Estructura Biselada de la M (Pata central, diagonal y pilar derecho) -->
    <path class="jm-frame-m"
          d="M 210 148 L 268 284 C 274 298, 286 298, 292 284 L 350 148 C 354 138, 362 132, 374 132 C 386 132, 396 142, 396 154 L 396 372 C 396 384, 386 394, 374 394 C 362 394, 352 384, 352 372 L 352 208 L 302 320 C 292 342, 268 342, 258 320 L 210 208 L 210 148 Z" />

    <!-- Bisel de la pata exterior derecha de la M -->
    <path class="jm-frame-m"
          d="M 374 116 C 360 116, 350 126, 348 140 L 348 180 L 396 180 L 396 372 C 396 390, 410 404, 428 404 C 446 404, 460 390, 460 372 L 460 154 C 460 132, 442 116, 420 116 L 374 116 Z" />

    <!-- 3. Chevron Superior Dorado (Crecimiento, velocidad y éxito comercial) -->
    <polygon class="jm-chevron"
             points="280,108 316,152 298,152 280,130 262,152 244,152" />

    <!-- 4. Canales de Neón Cian (Letra J) -->
    <path class="jm-neon-cyan" 
          d="M 188 142 L 188 326 C 188 358, 160 384, 126 384 C 94 384, 74 360, 74 334 C 74 326, 80 320, 88 320 C 96 320, 102 326, 102 334 C 102 346, 112 358, 126 358 C 142 358, 156 344, 156 326 L 156 132"
          stroke-width="7" 
          stroke-linecap="round" 
          stroke-linejoin="round" />

    <!-- 5. Canales de Neón Azul Cobalto (Letra M) -->
    <path class="jm-neon-blue"
          d="M 216 168 L 274 300 C 277 308, 283 308, 286 300 L 344 168 L 344 368 C 344 374, 348 380, 354 380 C 360 380, 364 374, 364 368 L 364 190 L 418 190 C 428 190, 436 198, 436 208 L 436 368"
          stroke-width="7"
          stroke-linecap="round"
          stroke-linejoin="round" />

    <!-- 6. Líneas de Reflejo de Cristal / Bisel Superior -->
    <path class="jm-bevel-highlight"
          d="M 152 120 L 198 120 M 378 120 L 424 120"
          stroke-width="3"
          stroke-linecap="round" />
  </g>
</svg>'''

    with open('scratch/responsive_jm.svg', 'w', encoding='utf-8') as f:
        f.write(svg_code)
    print("Generated scratch/responsive_jm.svg")

generate_responsive_svg()
