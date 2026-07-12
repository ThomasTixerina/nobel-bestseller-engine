# Novela Gráfica — Templates

---

## script.md

```markdown
# GUIÓN GRÁFICO: {Título}

## METADATOS
- **Formato:** [Short (15-60s, 3-6 paneles) / Medium (5-8 min, 8-15 paneles) / Large (8-15 min, 20-40 paneles)]
- **Estilo visual:** [Manga / Marvel / Anime / Mancha Negra / Ghibli / Looney Tunes / Cyberpunk / Pixel Art / Ukiyo-e / Watercolor / Retro 50s / Gothic / Doodle / Graffiti / Horror / Chibi / Fotorealismo / 3D Render]
- **Género:** [HFY Sci-Fi / Webtoon / Justice-Karma / Sci-Fi Explicado / Superación / Otro]
- **Total paneles:** {N}
- **Duración estimada:** {Tiempo}

## REGLAS CRÍTICAS (Motor 4 - Novela Gráfica)

### Regla de Amnesia IA (OBLIGATORIA)
Cada panel debe ser **autocontenido**. La IA olvida el contexto entre prompts.
- Repetir SIEMPRE: personaje (edad, pelo, ropa), entorno, iluminación
- NO asumir que la IA recuerda el panel anterior
- Si un personaje cambia de ropa, descríbelo como si fuera la primera vez

**Ejemplo MALO:** "El mismo guerrero ahora en la batalla"
**Ejemplo BUENO:** "Guerrero humano, 30s, pelo negro corto, armadura plateada rota, sangre en brazo izquierdo, espada láser azul en mano derecha, fondo campo de batalla humeante, luz anaranjada de explosiones, estilo Marvel cómic, viñeta gran angular"

### Regla de Duración
- **Short (TikTok/Reels/Shorts):** 15-60 segundos → 3-6 paneles
- **Medium (YouTube 5-8 min):** 8-15 paneles
- **Large (YouTube 8-15 min):** 20-40 paneles
- Texto por panel (voz en off): ~15-25 palabras = ~3-5 segundos locución

### Regla de Cámara (Variar planos)
Alternar cada 2-3 paneles para dinamismo:
1. **Plano general / establishing** — Situar escena
2. **Plano medio** — Diálogo / acción
3. **Primer plano** — Emoción, reacción
4. **Plano detalle** — Objeto clave, plot point
5. **Plano contrapicado** — Poder / amenaza
6. **Plano cenital** — Vulnerabilidad / escala

### Panelizados por Estilo
Cada estilo tiene su convención:
- **Manga:** Viñetas irregulares, screentones, líneas velocidad, onomatopeyas JP/EN
- **Marvel:** Full-bleed (sin bordes), splash pages, colores sólidos brillantes, halftone dots fondo
- **Looney Tunes:** Fondos simplificados, smears, formas redondeadas, exageración facial extrema
- **Mancha Negra:** Alto contraste, sombras masivas, siluetas, tinta negra sólida, rayado cruzado, 1 color acento opcional

---

## PANELES

### Panel 1/{N} — {0:00-0:05} — Plano General
🎨 **Descripción:** [Descripción visual completa, autocontenida, ~50-80 palabras]
🎙️ **Voz en off:** "[Texto locución ~15-25 palabras]"
✏️ **Notas:** [Movimiento cámara, transición siguiente panel, efectos especiales]

---

### Panel 2/{N} — {0:05-0:10} — Primer Plano
🎨 **Descripción:** [Descripción visual completa, autocontenida, ~50-80 palabras]
🎙️ **Voz en off:** "[Texto locución ~15-25 palabras]"
✏️ **Notas:** [Movimiento cámara, transición siguiente panel, efectos especiales]

---

### Panel 3/{N} — ...
...

---

## PROMPTS GENERACIÓN (Motor 3 - Generación)

### Para cada panel, generar prompt técnico:

**Seedance 2.0 (Video):**
`[Sujeto] + [Movimiento] + [Entorno] + [Estética] + [Cámara] + [Audio]`

**Kling 3.0 (Video):**
`Detalles sujeto + Entorno + Iluminación + Movimiento cámara + Intensidad movimiento (0-3) + Estilo/Tono + Diálogo/Audio`
- Multi-shot: `Shot 1 (5s):... Shot 2 (5s):...`
- Consistencia: `@CharacterName`
- Negativos: `Negative: motion blur, temporal flickering, extra limbs, face distortion`

**Nano Banana 2 (Imagen):**
`[Subject] + [Action] + [Location] + [Composition] + [Style]`
- Texto exacto en imagen: usar **comillas** `"TEXTO"` + fuente (ej. `Brush Script font`)
- Cámara: `shallow depth of field (f/1.8)`, `wide-angle lens`, `GoPro`, `Fujifilm`
- Resoluciones: 1K, 2K, 4K. Formatos: 16:9, 9:16, 21:9

**Veo 3.1 (Video):**
`[Cinematography] + [Subject] + [Action] + [Context] + [Style & Ambiance]`
- Timestamp Prompting: `[00:00-00:04] ... [00:04-00:08] ...`
- Sound Design: `Dialogue: "..."`, `SFX: [sonido]`, `Ambient noise: [sonido]`
- Cámara: `Crane shot`, `tracking shot`, `aerial view`, `POV shot`
```

---

## panel.md

```markdown
# PANEL {N}/{Total} — {Timestamp} — {Plano}

## METADATOS
- **Panel #:** {N}
- **Timestamp:** {ej: 0:00-0:05}
- **Plano:** [General / Medio / Primer plano / Detalle / Contrapicado / Cenital]
- **Estilo:** [Manga / Marvel / Mancha Negra / etc.]

## DESCRIPCIÓN VISUAL (Autocontenida - Regla Amnesia)
[Descripción completa ~50-80 palabras. Incluye SIEMPRE:
- Personaje: edad, pelo, ropa exacta
- Entorno: ubicación específica
- Iluminación: tipo, color, dirección
- Acción: qué ocurre en el panel
- Estilo: convenciones del estilo elegido (viñetas, colores, texturas)]

## VOZ EN OFF
"[Texto locución ~15-25 palabras = ~3-5 segundos]"

## NOTAS TÉCNICAS
- **Movimiento cámara:** [estático / pan / tilt / zoom / dolly / crane]
- **Transición a siguiente:** [corte / fundido / wipe / match cut / iris]
- **Efectos especiales:** [partículas / glow / motion lines / screentones / halftone / smear]
- **Onomatopeyas / Texto en viñeta:** [si aplica]

## PROMPTS GENERACIÓN (Motor 3)

### Seedance 2.0
`[Sujeto: {descripción}] + [Movimiento: {acción}] + [Entorno: {lugar}] + [Estética: {estilo}] + [Cámara: {plano}] + [Audio: {sonido}]`

### Kling 3.0
`[Detalles sujeto] + [Entorno] + [Iluminación] + [Movimiento cámara] + [Intensidad 0-3] + [Estilo/Tono] + [Diálogo/Audio]`
- `@CharacterName` para consistencia
- `Negative: motion blur, temporal flickering, extra limbs, face distortion`

### Nano Banana 2
`[Subject] + [Action] + [Location] + [Composition] + [Style]`
- Texto en imagen: `"TEXTO"` + `Brush Script font`
- Cámara: `shallow depth of field (f/1.8)` / `wide-angle lens`

### Veo 3.1
`[Cinematography] + [Subject] + [Action] + [Context] + [Style & Ambiance]`
- Timestamps: `[00:00-00:04] ...`
- Sound: `Dialogue: "..."`, `SFX: [sonido]`, `Ambient: [sonido]`
```

---

## character-sheet.md

```markdown
# HOJA PERSONAJE VISUAL: {Nombre}

## PASO 1 — Imagen de Referencia (Meta AI / Nano Banana 2)
**Prompt:**
> "Retrato de {Sujeto}, con {Facciones/Pelo}. Viste {Atuendo}. Está en {Escenario}. Iluminación {Luz}. Estilo {Calidad artística}."

## PASO 2 — Planilla Multi-Á Multi-Ángulo (Nano Banana 2 en Google Flow — 0 créditos)
**Layout 2 filas horizontales:**
- **Fila superior:** 4 fotos cuerpo completo (frente, perfil izq, perfil der, espaldas)
- **Fila inferior:** 3 retratos primer plano (frente, perfil izq, perfil der)
- Iluminación suave, neutra, realista
- Nada de CGI, 3D, ni estilización

**Prompt Planilla CON Referencia:**
> "Crea una hoja de identidad fotográfica multi-ángulo (planilla de personaje) basada estrictamente en la imagen de referencia cargada. Coincidencia exacta: reproduce la apariencia real. Realismo fotográfico. Fondo neutro. Dos filas: 4 cuerpo completo + 3 retratos. Iluminación suave. No CGI, no 3D."

**Prompt Planilla SIN Referencia:**
> "Crea una hoja de identidad fotográfica (planilla de personaje) de la siguiente persona: {DESCRIPCIÓN}. Layout 2 filas. Postura natural. Iluminación neutra realista."

## PASO 3 — Modificación (Cambiar outfit, edad, etc.)
Subir planilla como referencia + prompt modificación. Solo cambia lo indicado, mantiene persona idéntica.

**Prompt Modificación:**
> "Usa misma planilla como referencia. Mantén exactamente a la misma persona. Cambia únicamente la ropa por: {DESCRIPCIÓN}. La ropa debe comportarse como tela real. Sin cambios de iluminación, ángulo o postura."

## PASO 4 — Video Consistente
- **BO31 en Flow:** Planilla como **ingrediente** (20 créditos/video, 50 gratis/día)
- **Otras herramientas:** Generar imagen desde planilla → animar esa imagen

## FICHA TÉCNICA VISUAL
| Atributo | Valor |
|----------|-------|
| Edad aparente | |
| Pelo (color, corte, largo) | |
| Ojos (color, forma) | |
| Piel (tono, textura) | |
| Complexión | |
| Rasgos distintivos | |
| Outfit base | |
| Outfit variantes | |
| Accesorios fijos | |
| Paleta colores asociada | |
| Estilo visual default | |
```

---

## style-guide.md

```markdown
# GUÍA DE ESTILO VISUAL: {Título} — {Estilo elegido}

## ESTILO SELECCIONADO: {Manga / Marvel / Anime / Ghibli / Looney Tunes / Mancha Negra / Disney-Pixar / Steampunk / Cyberpunk / Pixel Art / Ukiyo-e / Watercolor / Retro 50s / Gothic / Doodle / Graffiti / Horror / Chibi / Fotorealismo / 3D Render}

## CONVENCIONES DEL ESTILO

| Aspecto | Especificación |
|---------|----------------|
| **Viñetas** | [Irregulares / Full-bleed / Simplificadas / Sin bordes / Screentones / Halftone dots / Sólidas] |
| **Líneas** | [Irregulares / Limpias / Gruesas negras / Finas / Nerviosas / Redondeadas] |
| **Color** | [Blanco-negro/grises / Vibrantes sólidos / Saturados / Tierra/cálidos / Neón magenta/cian / Paleta limitada / Sepia / Acromático+acento] |
| **Sombras** | [Screentones / Degradado / Crosshatching / Masivas / Mínimas / Dramáticas] |
| **Onomatopeyas** | [Japonés/Inglés / Integradas / Separadas / Estilizadas / Ausentes] |
| **Efectos** | [Líneas velocidad / Smears / Partículas / Glow / Motion blur / Sin efectos] |
| **Fondos** | [Detallados / Simplificados / Pintados a mano / Geométricos / Abstractos / Realistas] |
| **Expresiones** | [Exageradas / Sutiles / Estilizadas / Realistas / Extremas] |

## PALETA DE COLORES
| Color | Hex | Uso |
|-------|-----|-----|
| Primario | | |
| Secundario | | |
| Acento | | |
| Neutro claro | | |
| Neutro oscuro | | |
| Complementario | | |

## PERSONAJES — FICHAS VISUALES
(Vincular a `character-sheet.md` de cada personaje principal)

| Personaje | Hoja referencia | Paleta | Silueta clave |
|-----------|-----------------|--------|---------------|
| Prota | | | |
| Antag | | | |
| Secundario 1 | | | |

## ESCENAS CLAVE — REFERENCIAS VISUALES
| Panel/Capítulo | Descripción | Moodboard / Referencia |
|----------------|-------------|------------------------|
| Opening | | |
| Incidente | | |
| Midpoint | | |
| Clímax | | |
| Final | | |

## PROMPTS BASE POR ESTILO (Para Motor 3 - Generación)

### Manga
`Manga style, irregular panels, screentones, speed lines, Japanese/English onomatopoeia, black-white or grayscale, {subject}`

### Marvel/DC
`Marvel comic style, full-bleed panels, vibrant colors, thick black lines, halftone dots background, splash pages, {subject}`

### Mancha Negra
`Noir comic, high contrast black/white, massive shadows, silhouettes, solid black ink, crosshatching, single accent color optional, {subject}`

### Cyberpunk
`Cyberpunk neon magenta/cyan, dark backgrounds, eternal rain, night, implants, holograms, chromatic aberration, {subject}`

### Ghibli
`Ghibli style, soft watercolor, hand-painted backgrounds, earth tones, natural light, warm nostalgic, {subject}`

### Pixel Art
`Pixel art 16-bit, limited palette, sprites, tiles, scanlines, retro gaming aesthetic, {subject}`

---

## CHECKLIST CONSISTENCIA VISUAL
- [ ] Todos los paneles siguen Regla Amnesia (autocontenidos)
- [ ] Planillas personaje creadas y usadas como referencia
- [ ] Paleta colores consistente en toda la obra
- [ ] Convenciones de estilo respetadas (viñetas, líneas, sombras)
- [ ] Cámaras variadas cada 2-3 paneles
- [ ] Transiciones suaves entre paneles
- [ ] Onomatopeyas/texto en viñeta siguen convención del estilo
```