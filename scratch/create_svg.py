import os
from PIL import Image
import xml.etree.ElementTree as ET

svg_content = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <defs>
    <!-- Fondo con gradiente profundo y premium -->
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0A1628" />
      <stop offset="50%" stop-color="#0F284E" />
      <stop offset="100%" stop-color="#060D1A" />
    </linearGradient>

    <!-- Resplandor superior sutil -->
    <radialGradient id="topGlow" cx="50%" cy="18%" r="65%">
      <stop offset="0%" stop-color="#38BDF8" stop-opacity="0.25" />
      <stop offset="60%" stop-color="#1D4ED8" stop-opacity="0.10" />
      <stop offset="100%" stop-color="#0F284E" stop-opacity="0" />
    </radialGradient>

    <!-- Gradiente dorado Justi para el anillo orbital y acentos -->
    <linearGradient id="goldGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FDE68A" />
      <stop offset="30%" stop-color="#F59E0B" />
      <stop offset="70%" stop-color="#D97706" />
      <stop offset="100%" stop-color="#B45309" />
    </linearGradient>

    <!-- Gradiente azul zafiro a cian para la estructura principal -->
    <linearGradient id="blueStemGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#38BDF8" />
      <stop offset="40%" stop-color="#2563EB" />
      <stop offset="100%" stop-color="#1D4ED8" />
    </linearGradient>

    <!-- Gradiente para el gancho inferior del isotipo J -->
    <linearGradient id="hookGrad" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#0284C7" />
      <stop offset="50%" stop-color="#38BDF8" />
      <stop offset="100%" stop-color="#F59E0B" />
    </linearGradient>

    <!-- Sombra para dar profundidad tridimensional -->
    <filter id="mainShadow" x="-15%" y="-15%" width="130%" height="130%">
      <feDropShadow dx="0" dy="16" stdDeviation="14" flood-color="#020814" flood-opacity="0.65" />
    </filter>

    <filter id="goldGlow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="0" stdDeviation="8" flood-color="#F59E0B" flood-opacity="0.5" />
    </filter>
  </defs>

  <!-- Contenedor squircle con borde sutil -->
  <rect width="512" height="512" rx="112" fill="url(#bgGrad)" />
  <rect width="512" height="512" rx="112" fill="url(#topGlow)" />
  <rect width="504" height="504" x="4" y="4" rx="108" fill="none" stroke="#38BDF8" stroke-width="2.5" stroke-opacity="0.25" />

  <!-- Grupo central de la Marca JustiMobile -->
  <g filter="url(#mainShadow)">
    <!-- 1. Silueta estilizada de dispositivo móvil / Terminal POS (Fondo interior) -->
    <rect x="176" y="96" width="160" height="260" rx="36" fill="#13233F" stroke="#1E3A6E" stroke-width="3" opacity="0.9" />
    
    <!-- Pantalla táctil del móvil -->
    <rect x="190" y="128" width="132" height="184" rx="20" fill="#0B172E" />

    <!-- 2. Anillo orbital dorado herencia Justi (Elipse en perspectiva 3D) parte trasera -->
    <path d="M 120 220 C 140 180, 340 130, 400 170" fill="none" stroke="#D97706" stroke-width="7" stroke-linecap="round" opacity="0.6" />

    <!-- 3. Isotipo Monograma "J" en relieve y curvatura fluida de alta tecnología -->
    <!-- Columna vertical del monograma J (Cuerpo de conexión móvil) -->
    <path d="M 288 152 L 288 288 C 288 338, 252 368, 206 368 C 160 368, 134 336, 134 298 C 134 286, 144 276, 156 276 C 168 276, 178 286, 178 298 C 178 316, 188 332, 206 332 C 228 332, 246 314, 246 288 L 246 152 C 246 141, 255 132, 267 132 C 279 132, 288 141, 288 152 Z" 
          fill="url(#blueStemGrad)" />

    <!-- 4. Resplandor / Línea de energía ascendente en el gancho del J -->
    <path d="M 148 292 C 148 340, 182 364, 214 364 C 256 364, 284 334, 284 290" 
          fill="none" stroke="url(#hookGrad)" stroke-width="6" stroke-linecap="round" />

    <!-- 5. Anillo orbital dorado herencia Justi parte frontal (Pasa por delante del J) -->
    <path d="M 400 170 C 420 185, 390 230, 310 255 C 230 280, 100 270, 120 220" 
          fill="none" stroke="url(#goldGrad)" stroke-width="9" stroke-linecap="round" filter="url(#goldGlow)" />

    <!-- 6. Ondas Contactless / NFC superiores en color Oro (Símbolo de cobro y conectividad móvil) -->
    <path d="M 295 110 C 315 110, 332 120, 342 135" fill="none" stroke="url(#goldGrad)" stroke-width="5" stroke-linecap="round" />
    <path d="M 312 95 C 342 95, 365 110, 378 132" fill="none" stroke="url(#goldGrad)" stroke-width="5" stroke-linecap="round" opacity="0.8" />
    <path d="M 330 80 C 368 80, 398 100, 414 128" fill="none" stroke="url(#goldGrad)" stroke-width="5" stroke-linecap="round" opacity="0.5" />

    <!-- 7. Detalle de Chip inteligente / tarjeta dorada en la base del POS -->
    <rect x="238" y="324" width="36" height="6" rx="3" fill="url(#goldGrad)" />
    <circle cx="256" cy="386" r="6" fill="#38BDF8" opacity="0.8" />
  </g>

  <!-- 8. Tipografía institucional JUSTIMOBILE en la base -->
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
        font-size="12" 
        font-weight="700" 
        letter-spacing="4" 
        fill="#F59E0B">
    SISTEMA POS &amp; CRM
  </text>
</svg>
"""

with open("scratch/test-logo.svg", "w", encoding="utf-8") as f:
    f.write(svg_content)

print("SVG created successfully!")
