# Novela Gráfica — Templates

---

## style-guide.md

```markdown
# GUÍA DE ESTILO VISUAL: {Título} — {Estilo elegido}

## ESTILO SELECCIONADO: {Manga / Marvel / Anime / Ghibli / Looney Tunes / Mancha Negra / Disney-Pixar / Steampunk / Cyberpunk / Pixel Art / Ukiyo-e / Watercolor / Retro 50s / Gothic / Doodle / Graffiti / Horror / Chibi / Fotorealismo / 3D Render}

## CONVENCIONES DEL ESTILO

| Aspecto | Especificación |
|---------|----------------|
| **Viñetas** | [Irregulares / Full-bleed / Rectangulares / Sin bordes / Formas orgánicas] |
| **Línea** | [Screentones / Sólida / Variable / Brush / Pixel / Caligráfica] |
| **Color** | [Blanco-Negro / Paleta limitada / Saturado / Pastel / Neón / Sepia / Monocromo + acento] |
| **Sombreado** | [Crosshatching / Halftone dots / Cel-shaded / Acuarela / Gradiente / Plano] |
| **Onomatopeyas** | [Japonés/Inglés / Integradas / Separadas / Estilizadas] |
| **Efectos velocidad** | [Líneas velocidad / Smears / Motion blur / Estelas] |
| **Expresiones** | [Exageradas / Sutiles / Realistas / Estilizadas] |
| **Fondos** | [Detallados / Simplificados / Abstractos / Establecimiento] |

## PALETA DE COLORES

### Primarios (3-5)
| Color | Hex | Uso |
|-------|-----|-----|
| | | Personaje principal / Ambiente / Acción |

### Secundarios (2-3)
| Color | Hex | Uso |
|-------|-----|-----|
| | | Contraste / Detalles / Emoción |

### Acentos (1-2)
| Color | Hex | Uso |
|-------|-----|-----|
| | | Peligro / Magia / Enfoque / Clímax |

## TIPOGRAFÍA

| Elemento | Fuente | Tamaño | Estilo |
|----------|--------|--------|--------|
| **Títulos capítulos** | | | |
| **Diálogo** | | | |
| **Voz en off / Narrador** | | | |
| **Onomatopeyas** | | | |
| **Textos UI / Créditos** | | | |

## PERSONAJES — ESPECIFICACIONES VISUALES

| Personaje | Silueta | Paleta | Rasgo distintivo | Expresión default |
|-----------|---------|--------|------------------|-------------------|
| Prota | | | | |
| Antag | | | | |
| Secundario 1 | | | | |
| Secundario 2 | | | | |

## REGLAS DE CONSISTENCIA (Motor 4 - Regla Amnesia)

1. **Cada panel autocontenido:** Repetir SIEMPRE descripción completa personaje + entorno + luz
2. **Outfit changes:** Si cambia ropa, nueva descripción completa (no "misma ropa")
3. **Iluminación:** Especificar en cada panel (hora, fuente, color, dirección)
4. **Estilo viñeta:** Mantener convención del estilo elegido en 100% paneles
5. **Onomatopeyas:** Usar convención del estilo (katakana, inglés, integradas)

## REFERENCIAS VISUALES (Moodboard)

| Imagen | Qué referencia | Panel/escena aplicable |
|--------|----------------|------------------------|
| | | |
| | | |
| | | |

## PROMPTS BASE POR HERRAMIENTA

### Seedance 2.0 (Video)
`[Sujeto: {desc}] + [Movimiento: {acción}] + [Entorno: {lugar}] + [Estética: {estilo}] + [Cámara: {plano}] + [Audio: {sonido}]`

### Kling 3.0 (Video)
`[Detalles sujeto] + [Entorno] + [Iluminación] + [Movimiento cámara] + [Intensidad 0-3] + [Estilo/Tono] + [Diálogo/Audio]`
- `@CharacterName` consistencia
- `Negative: motion blur, temporal flickering, extra limbs, face distortion`

### Nano Banana 2 (Imagen)
`[Subject] + [Action] + [Location] + [Composition] + [Style]`
- Texto exacto: `"TEXTO"` + `Brush Script font`
- Cámara: `shallow depth of field (f/1.8)` / `wide-angle lens`

### Veo 3.1 (Video)
`[Cinematography] + [Subject] + [Action] + [Context] + [Style & Ambiance]`
- Timestamps: `[00:00-00:04] ...`
- Sound: `Dialogue: "..."`, `SFX: [sonido]`, `Ambient: [sonido]`
```