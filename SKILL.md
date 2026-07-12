---
name: nobel-bestseller-engine
description: "Pipeline de escritura para novelas que combina arquitectura de bestsellers (estructura, ritmo, hooks, giros) con profundidad temática y estilo literario de premios Nobel. Incluye 4 fases: Intake → Estructura → Dramatización → Empaquetado. Soporta novela escrita y novela gráfica. Usa NotebookLM como base de conocimiento."
license: MIT
compatibility: opencode
metadata:
  author: "Thomas Tixerina"
  version: "1.0.0"
  tags: ["writing", "novel", "bestseller", "nobel", "creative-writing", "graphic-novel", "story-structure"]
  argument-hint: <project-name>
---

# Nobel-Bestseller Engine

Pipeline de escritura en **4 fases** que transforma una idea en novela con arquitectura de bestseller y alma de Nobel.

## Arquitectura

```
[IDEA] → FASE 0 INTAKE → FASE 1 ESTRUCTURA → FASE 2 DRAMATIZACIÓN → FASE 3 EMPAQUETADO → [NOVELA LISTA]
              ↓              ↓                   ↓                      ↓
           Diagnóstico   9 beats + 27      Escenas beat-by-beat    Voz + Símbolos + Polish
           + Fuentes     micro-beats       + hooks + subtexto      4 pasadas + Paquete editorial
           priorizadas   + arcos + giros   + ritmo alternado       + Metadatos BISAC
```

## Fases

### Fase 0 — Intake & Diagnóstico
- Plantilla `INTAKE.md` guiada (logline, premisa, protagonista, tema, referencias)
- Consulta a NotebookLM: "Analiza esta intake y sugiere 3 estructuras maestras"
- Output: `DIAGNOSTICO.md` + `REFERENCIAS_SELECCIONADAS.md`
- **Gate 0**: Intake completo + diagnóstico coherente

### Fase 1 — Estructura (Esqueleto)
- `ESTRUCTURA_MAESTRA.md`: 3 actos → 9 beats principales → 27 micro-beats ejecutables
- `ARCOS_PERSONAJE.md`: Prota (herida→mentira→verdad), Antag, 2-4 secundarios
- `GIROS.md`: 3 mayores (cambian dirección) + 6-9 menores (pinch points)
- `TIMELINE.md`: Cronología día a día + anacronías
- `MAPA_TEMATICO.md`: Tema → 3 preguntas dramáticas → 3-5 símbolos recurrentes
- **Gate 1**: Checklist 9 criterios obligatorios

### Fase 2 — Dramatización (Carne)
- Template `ESCENA.md` por micro-beat: objetivo, conflicto, 3-5 beats internos, giro escena, diálogo clave (subtexto), 5 sentidos, hooks entrada/salida, ritmo (expandir/comprimir)
- `CAPITULOS.md`: Agrupación escenas → capítulos (15-25 típicos)
- `RITMO_MAP.md`: Gráfico tensión por capítulo
- **Gate 2**: Lectura en frío (solo hooks + tabla capítulos) — pacing, agencia prota ≥70%, subtexto 100%

### Fase 3 — Empaquetado (Piel)
- `VOZ_NARRATIVA.md`: Firma del narrador (distancia, léxico 50 palabras propias, ritmo sintáctico, metáfora sistémica)
- `TEMAS_SIMBOLOS.md`: Evolución 3 actos por símbolo + 2-3 ambigüedades controladas
- `POLISH_LOG.md`: 4 pasadas (claridad, fuerza, musicalidad, consistencia)
- `PAQUETE_EDITORIAL/`: Sinopsis 150/500 palabras, query letter, muestra (cap 1-3 + mitad + final), metadatos BISAC
- **Gate 3**: Voz 100% consistente + tema resuelto + 0 typos + paquete completo

## Base de Conocimiento: NotebookLM

**Cuaderno central:** `Asistente de Escritura de una Novela paso a paso` (ID: `12123e71-9886-408d-ad24-f3998c5d9478`)

**51 fuentes categorizadas:**

| Categoría | Fuentes clave | Uso en pipeline |
|-----------|---------------|-----------------|
| **Bestseller Structure** | Bookfox (12 steps), Jenkins (23 steps), Goins, Ategeka, Sanderson Lectures #3,#5, Guía Pro | Fase 1: beats, arcos, giros, midpoint types |
| **Nobel Depth** | Rogers (20 tips), NowNovel (8 tips), Bellow, Sanderson | Fase 3: voz, símbolos, subtexto, ambigüedad |
| **Craft/Scene** | Ellen Brock, Morales (Regla 3), Hawk (self-edit), 4 stages editing | Fase 2: escena, diálogo, regla 3, mostrar no contar |
| **Publishing** | Lulu (print), Editorial US, EDIUNC, Maquetación | Fase 3: paquete editorial, formato |
| **AI Tools** | Copilot, myStylus, Sonix (2025/2026 reviews) | Prompts optimizados por fase |

## Novela Gráfica (Soporte Nativo)

Aprovecha `content-prompt-motor` (Motor 4: Novela Gráfica):

| Elemento | Novela Escrita | Novela Gráfica |
|----------|----------------|----------------|
| **Unidad** | Escena | Panel |
| **Template** | `scene.md` | `panel.md` (regla amnesia IA) |
| **Salida** | Prosa | Guion + descripciones visuales autocontenidas |
| **Estilos** | Voz narrativa | 20 estilos visuales (Manga, Marvel, Mancha Negra, etc.) |
| **Formato** | Capítulos | Páginas / Spreads |
| **Prompts** | Redacción | Generación imagen (Seedance, Kling, Nano Banana, Veo) |

## Uso en OpenCode

```bash
# Cargar skill
opencode skill load nobel-bestseller-engine

# Fase 0 — Intake
> Ejecuta Fase 0 para "Mi Novela"
> Genera DIAGNOSTICO.md con estructura recomendada

# Fase 1 — Estructura
> Ejecuta Fase 1 usando INTAKE.md
> Genera ESTRUCTURA_MAESTRA.md, ARCOS_PERSONAJE.md, GIROS.md, TIMELINE.md
> Valida Gate 1

# Fase 2 — Dramatización
> Ejecuta Fase 2 beat por beat
> Genera escenas en ESCENAS/
> Valida Gate 2

# Fase 3 — Empaquetado
> Ejecuta Fase 3 sobre manuscrito completo
> Genera MANUSCRITO_FINAL.md + PAQUETE_EDITORIAL/
> Valida Gate 3
```

## Integración NotebookLM (Prompts de Consulta)

### Investigación durante cualquier fase:
```
Consulta NotebookLM notebook_id=12123e71-9886-408d-ad24-f3998c5d9478:
"Busca en las fuentes [Bookfox / Sanderson / Nobel tips / Editing guides]
información sobre [tema específico: giros de acto / voz narrativa / pacing / etc.].
Dame cita textual + aplicación práctica para mi novela actual."
```

### Validación de Gates:
```
Consulta NotebookLM:
"Revisa mi [ESTRUCTURA_MAESTRA / ESCENAS / MANUSCRITO] contra
los criterios del GATE [1/2/3]. ¿Qué falla? Dame 3 correcciones concretas
con ejemplos de las fuentes."
```

## Estructura de Carpetas del Proyecto

```
nobel-bestseller-engine/
├── SKILL.md                          ← Este archivo
├── README.md                         ← Documentación pública GitHub
├── LICENSE                           ← MIT
├── .github/workflows/validate-skill.yml
├── .opencode/INSTALL.md                ← Instrucciones OpenCode
├── .agents/INSTALL.md                  ← Instrucciones Antigravity
├── skills/nobel-bestseller-engine/     ← Para npx skills (cross-platform)
│   ├── SKILL.md
│   ├── scripts/
│   │   ├── export-notebooklm.py
│   │   ├── validate-gates.py
│   │   └── wordcount.py
│   ├── references/
│   │   ├── bestsellers-analysis.md
│   │   ├── nobel-analysis.md
│   │   └── sources.md
│   └── templates/
│       ├── novel-written/
│       │   ├── chapter.md
│       │   ├── scene.md
│       │   └── character-sheet.md
│       └── novel-graphic/
│           ├── script.md
│           ├── panel.md
│           ├── character-sheet.md
│           └── style-guide.md
├── pipeline/
│   ├── 00-intake.md
│   ├── 01-estructura.md
│   ├── 02-dramatizacion.md
│   └── 03-empaquetado.md
└── docs/
    ├── QUICKSTART.md
    ├── PHASE_GUIDE.md
    ├── GENRE_GUIDES.md
    └── FAQ.md
```

## Notas de Implementación

1. **Una fase a la vez.** No avanzar sin pasar el Gate.
2. **NotebookLM como oráculo.** Decisiones estructurales/stylísticas validadas contra fuentes.
3. **Checkpoint humano.** En cada Gate, el usuario aprueba antes de continuar.
4. **Memoria.** `DECISIONES.md` registra todo para consistencia.
5. **Iteración controlada.** Máx 2 vueltas por Gate. Si falla 2 veces → rediseñar Intake.

## Próximos Pasos Inmediatos

1. ✅ Skill diseñado (este archivo)
2. ⬜ Crear repo GitHub `nobel-bestseller-engine`
3. ⬜ Exportar 51 fuentes NotebookLM → `skills/nobel-bestseller-engine/references/`
4. ⬜ Escribir 4 plantillas pipeline + templates novela/gráfica
5. ⬜ README + docs + CI/CD
6. ⬜ Release v1.0 + anunciar