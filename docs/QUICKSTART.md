# QUICKSTART — Nobel-Bestseller Engine en 5 minutos

> Para escritores que quieren empezar **ya**.

---

## 1. Instala el Skill (elige tu plataforma)

### OpenCode CLI / IDE
```bash
# Opción A: Copia directa (recomendado)
cp -r skills/nobel-bestseller-engine ~/.config/opencode/skills/

# Opción B: npx skills (cross-platform)
npx skills add ThomasTixerina/nobel-bestseller-engine --skill nobel-bestseller-engine -a opencode
```

### Antigravity CLI
```bash
cp -r skills/nobel-bestseller-engine ~/.gemini/antigravity-cli/skills/
# En Antigravity CLI: /skills → verifica que aparece
```

### Antigravity IDE
```bash
cp -r skills/nobel-bestseller-engine ~/.gemini/config/skills/
# En IDE: pregunta "What skills are available?"
```

---

## 2. Carga el Skill y Empieza

```bash
# OpenCode
opencode skill load nobel-bestseller-engine

# Luego en el chat:
> Ejecuta Fase 0 para "Mi Novela"
```

---

## 3. Completa la Entrevista (Fase 0)

El skill te guiará preguntando:

| Pregunta | Ejemplo de respuesta buena |
|----------|----------------------------|
| **Título provisional** | "Taxista a Dentista" |
| **Género principal** | "Literary Fiction / Autoficción" |
| **Logline (1 frase)** | "Un taxista de 50 años decide estudiar odontología mientras su matrimonio se desmorona, descubriendo que arreglar dientes es más fácil que arreglar vidas." |
| **Premisa (3 frases)** | "Situación: Taxista veterano ve su mundo cambiar con apps. Complicación: Decide estudiar odontología a los 50. Stakes: Su orgullo, su matrimonio y su identidad están en juego." |
| **Protagonista** | Nombre, edad, herida, mentira, deseo, necesidad, miedo, habilidad, defecto |
| **Tema central** | "Dignidad vs supervivencia, identidad de clase, segundas oportunidades" |
| **3-5 novelas referentes** | Título + Autor + "Qué admiro específicamente" |

---

## 4. Valida Gate 0 → Fase 1

El skill genera `DIAGNOSTICO.md` con:
- Estructura recomendada (3 actos / 5 actos / Viaje del héroe / etc.)
- Puntos de riesgo identificados
- Fuentes prioritarias de tu NotebookLM

**Tú apruebas** → Ejecuta Fase 1.

---

## 5. Estructura Completa (Fase 1)

Genera 5 archivos en `projects/{novela}/01-estructura/`:
- `ESTRUCTURA_MAESTRA.md` — 9 beats + 27 micro-beats
- `ARCOS_PERSONAJE.md` — Prota, antag, secundarios
- `GIROS.md` — 3 mayores + 6-9 menores
- `TIMELINE.md` — Cronología día a día
- `MAPA_TEMATICO.md` — Tema → 3 preguntas → 3-5 símbolos

**Gate 1:** Checklist 9 criterios. ¿Apruebas? → Fase 2.

---

## 6. Escribe Escena a Escena (Fase 2)

Por cada micro-beat:
```
> Escribe escena 4.1
```
Genera `CH01_SC01.md` con: objetivo, conflicto, 3-5 beats internos, giro escena, diálogo con subtexto, 5 sentidos, hooks entrada/salida, ritmo (expandir/comprimir).

**Gate 2:** Lectura en frío (solo hooks + tabla capítulos). Pacing, agencia prota ≥70%, subtexto 100%.

---

## 7. Polish Final (Fase 3)

4 pasadas sobre manuscrito completo:
1. **Claridad** — Elimina ambigüedad no intencional
2. **Fuerza** — Verbos fuertes, sustantivos precisos, 0 adverbios -ly
3. **Musicalidad** — Lee en voz alta, ajusta cadencia
4. **Consistencia** — Nombres, fechas, detalles, voz

Genera paquete editorial: sinopsis 150/500 palabras, query letter, muestra (cap 1-3 + medio + final), metadatos BISAC.

**Gate 3:** Checklist final 100% ✓.

---

## Estructura de Proyecto Generada

```
projects/mi-novela/
├── 00-intake/          ← INTAKE.md, DIAGNOSTICO.md, REFERENCIAS.md
├── 01-estructura/      ← ESTRUCTURA_MAESTRA.md, ARCOS.md, GIROS.md, TIMELINE.md, MAPA.md
├── 02-dramatizacion/   ← ESCENAS/CH##_SC##.md, CAPITULOS.md, RITMO_MAP.md
├── 03-empaquetado/     ← MANUSCRITO_FINAL.md, VOZ.md, TEMAS.md, POLISH_LOG.md, PAQUETE_EDITORIAL/
├── personajes/         ← Fichas detalladas
├── capitulos/          ← Borradores por capítulo
├── timeline.md         ← Cronología maestra
└── DECISIONES.md       ← Registro decisiones por Gate
```

---

## Comandos Útiles

```bash
# Ver estadísticas del proyecto
python skills/nobel-bestseller-engine/scripts/wordcount.py projects/mi-novela/

# Validar Gates automáticamente
python skills/nobel-bestseller-engine/scripts/validate-gates.py projects/mi-novela/ --gate 1

# Exportar fuentes NotebookLM a local
python skills/nobel-bestseller-engine/scripts/export-notebooklm.py
```

---

## Novela Gráfica (Modo Alternativo)

Al iniciar di: *"Quiero novela gráfica estilo Manga"*
- Usa templates `novel-graphic/` (panel.md, script.md, character-sheet.md, style-guide.md)
- Regla Amnesia IA: cada panel autocontenido
- 20 estilos visuales + prompts Seedance/Kling/Nano Banana/Veo
- Planilla personaje 4+3 (Meta AI / Nano Banana 2 → 0 créditos)

---

## ¿Problemas?

| Síntoma | Solución |
|---------|----------|
| Skill no aparece | Verifica carpeta `nobel-bestseller-engine/` con `SKILL.md` dentro + reinicia app |
| NotebookLM no responde | `notebooklm-mcp-auth` de nuevo |
| Gates no validan | Archivos en `projects/{novela}/01-estructura/` etc. |
| Prompts muy largos | Divide en sub-prompts; usa `references/` como contexto |

---

## Próximos Pasos

1. ✅ Instala skill
2. ✅ Carga en OpenCode/Antigravity
3. ✅ `> Ejecuta Fase 0 para "Mi Novela"`
4. 📝 Completa entrevista
5. 🚀 ¡Escribe tu novela!

---

**¿Listo?** Abre OpenCode y escribe: `opencode skill load nobel-bestseller-engine`