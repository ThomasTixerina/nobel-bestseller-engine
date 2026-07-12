# Novela Gráfica — Templates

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