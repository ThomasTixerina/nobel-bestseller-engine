name: nobel-bestseller-engine
description: "Pipeline de escritura para novelas que combina arquitectura de bestsellers (estructura, ritmo, hooks, giros) con profundidad temática y estilo literario de premios Nobel. 4 fases: Intake → Estructura → Dramatización → Empaquetado. Soporta novela escrita y novela gráfica. Base de conocimiento: NotebookLM."
license: MIT
compatibility: opencode
metadata:
  author: Thomas Tixerina
  version: "1.0.0"
  tags: ["writing", "novel", "bestseller", "nobel", "creative-writing", "graphic-novel"]
  argument-hint: <project-name>
  notebooklm-notebook-id: "12123e71-9886-408d-ad24-f3998c5d9478"
---

# Nobel-Bestseller Engine

Pipeline de escritura en **4 fases** que transforma una idea en novela con arquitectura de bestseller y alma de Nobel.

## Arquitectura General

```
[IDEA / CONCEPTO INICIAL]
         ↓
┌─────────────────────────────────────┐
│ FASE 0 — INTAKE & DIAGNÓSTICO       │
│ • Perfil novela (género, tono)      │
│ • Análisis referencias usuario      │
│ • Setup NotebookLM + fuentes base   │
└─────────────────┬───────────────────┘
                  ↓
┌─────────────────────────────────────┐
│ FASE 1 — ESTRUCTURA (ESQUELETO)     │
│ • Arco maestro (3 actos + 9 beats)  │
│ • Arcos personaje (prota + antag)   │
│ • Sistema giros (major + minor)     │
│ • Timeline + cronología interna     │
│ GATE: Validación estructural        │
└─────────────────┬───────────────────┘
                  ↓
┌─────────────────────────────────────┐
│ FASE 2 — DRAMATIZACIÓN (CARNE)      │
│ • Escenas beat-by-beat              │
│ • Diálogo con subtexto              │
│ • Ritmo: compresión/expansión       │
│ • Hooks apertura/cierre capítulo    │
│ GATE: Lectura en frío (pacing)      │
└─────────────────┬───────────────────┘
                  ↓
┌─────────────────────────────────────┐
│ FASE 3 — EMPAQUETADO (PIEL)         │
│ • Voz narrativa + estilo Nobel      │
│ • Profundidad temática + símbolos   │
│ • Polish: línea a línea             │
│ • Formato final + metadatos         │
│ GATE: Lectura completa + checklist  │
└─────────────────┬───────────────────┘
                  ↓
        [NOVELA LISTA PARA EDITORIAL]
```

## Base de Conocimiento: NotebookLM

**Cuaderno central:** `Asistente de Escritura de una Novela paso a paso` (ID: `12123e71-9886-408d-ad24-f3998c5d9478`)

**Fuentes clave por categoría:**

### ADN Bestseller (Estructura comercial)
- `09aea82f-d704-4f2a-be0b-1d312503368b` — 12 Steps to Write a Bestselling Novel (Bookfox)
- `ee78cdc7-93f3-4a80-942c-a4d43942de3e` — 23 Simple Steps from a Bestseller (Jerry Jenkins)
- `30` — How to Write a Bestseller (Jeff Goins)
- `48` — Simple Author Writing Tips (Kinetic Digital)
- `49` — From Concept to Bestseller in 9 Steps (Christopher Ategeka)
- `72b786a8-75d7-4114-9380-16f93f77ff8f` — Guía profesional estructuración obras maestras (doc subido)

### ADN Nobel (Profundidad literaria)
- `68bf5d96-b00b-4484-a703-bc0c8ebda958` — 20 Tips Writing Like Nobel Winner
- `1cef3625-c327-43dd-b75f-ce105df085bb` — 8 Writing Tips from Nobel Authors (NowNovel)
- `43` — Saul Bellow Writing Advice (Literary Hub)
- `7e033d56-1622-4292-a1b1-f5492488aa41` — Brandon Sanderson: Story Structures
- `81fda79e-a514-4b12-8020-547c5c25188a` — Brandon Sanderson: Character Creation

### Proceso & Herramientas
- `27` — Ellen Brock (editing)
- `28` — Fases proceso editorial (Univ. Sevilla)
- `29` — Four Stages of Book Editing
- `35-38` — AI writing tools reviews
- `44` — Self-editing guide (Tiffany Hawk)
- `46` — Regla de 3 en escritura (Diana P. Morales)

## FASE 0 — INTAKE & DIAGNÓSTICO

### Inputs requeridos (INTAKE.md)
```markdown
- Título provisional, Género principal, Subgénero/tonos
- Logline (1 frase), Premisa central (3 frases)
- Protagonista: nombre, edad, herida, deseo, mentira, necesidad, defecto, habilidad
- Antagonista / fuerza opuesta
- Tema central + 3 preguntas dramáticas + símbolos potenciales
- Referencias usuario: 3-5 novelas "suenan a lo que quiero"
- Longitud objetivo, Deadline
```

### Acciones
1. Crear `INTAKE.md` en `projects/{novela}/00-intake/`
2. Consultar NotebookLM: *"Analiza esta intake y sugiere 3 estructuras maestras compatibles"*
3. Verificar fuentes en NotebookLM — agregar faltantes si necesario
4. Generar `DIAGNOSTICO.md` con: estructura recomendada, puntos de riesgo, fuentes prioritarias

### Output: `projects/{novela}/00-intake/`
- `INTAKE.md`
- `DIAGNOSTICO.md`
- `REFERENCIAS_SELECCIONADAS.md`

## FASE 1 — ESTRUCTURA (ESQUELETO)

### Prompt principal (NotebookLM)
```
Eres un arquitecto de novelas bestseller con sensibilidad Nobel.
Basándote en: INTAKE.md + fuentes (Bookfox, Jenkins, Sanderson, Save the Cat) + referencias usuario

Genera:
1. ESTRUCTURA MAESTRA: 3 actos → 9 beats principales → 27 micro-beats
   Para cada beat: qué ocurre, quién cambia, qué info se revela, tensión (1-10)
2. ARCOS PERSONAJE: Prota (herida → mentira → verdad), Antag, 2-3 secundarios
3. SISTEMA GIROS: 3 mayores (act breaks) + 6-9 menores (pinch points, revelations)
4. TIMELINE: Cronología día a día + flashbacks/flashforwards
5. MAPA TEMÁTICO: Tema central → 3 preguntas dramáticas → símbolos recurrentes

Formato: Markdown con tablas. Cada beat ejecutable (escena única o secuencia).
```

### Entregables: `projects/{novela}/01-estructura/`
- `ESTRUCTURA_MAESTRA.md` — 9 beats + 27 micro-beats
- `ARCOS_PERSONAJE.md` — Fichas completas
- `GIROS.md` — Tabla giros mayores/menores
- `TIMELINE.md` — Cronología visual
- `MAPA_TEMATICO.md` — Temas, preguntas, símbolos

### GATE 1 — Validación Estructural
- [ ] 9 beats cubren: Hook, Inciting Incident, Plot Point 1, Midpoint, Plot Point 2, Climax, Resolution
- [ ] Prota: Herida → Mentira → Verdad → Acción final
- [ ] Cada acto tiene escalada de stakes
- [ ] 3 giros mayores cambian dirección (no solo complican)
- [ ] Timeline coherente (sin agujeros temporales)
- [ ] Tema emerge orgánicamente de conflictos

## FASE 2 — DRAMATIZACIÓN (CARNE)

### Prompt principal (NotebookLM)
```
Eres un novelista que escribe escena por escena.
Fuentes: Sanderson Character Creation, Ellen Brock editing, Jerry Jenkins, regla de 3 (Diana P. Morales).

Para CADA micro-beat de ESTRUCTURA_MAESTRA.md:

Genera ESCENA completa:
1. OBJETIVO ESCENA: Qué quiere el POV character al entrar
2. CONFLICTO: Obstáculo (interno/externo/relacional)
3. BEATS INTERNOS: 3-5 beats (acción → reacción → decisión)
4. GIRO ESCENA: Pequeño cambio al salir vs entrar
5. DIÁLOGO CLAVE: 1-3 intercambios con subtexto (lo que NO se dice)
6. DETALLES SENSORIALES: 5 sentidos + propriocepción (mínimo 3)
7. RITMO: ¿Comprimir (resumen) o Expandir (tiempo real)? Justifica.
8. HOOK ENTRADA: Primera línea que arrastra
9. HOOK SALIDA: Última línea que empuja al siguiente capítulo

Reglas ADN Nobel:
- Voz: específica, no genérica. Un adjetivo preciso > tres vagos.
- Subtexto: Lo importante no se dice, se filtra.
- Regla de 3: Agrupa en treses (acciones, detalles, repeticiones).
- Metáfora sistémica: Cada 3-4 escenas, un símbolo que resuene con el tema.
```

### Entregables: `projects/{novela}/02-dramatizacion/`
- `ESCENAS/` — Un archivo por escena: `CH01_SC01.md`, `CH01_SC02.md`...
- `CAPITULOS.md` — Agrupación escenas en capítulos (15-25 típicos)
- `RITMO_MAP.md` — Gráfico tensión por capítulo

### GATE 2 — Lectura en Frío (Pacing)
Leer SOLO: `CAPITULOS.md` + primeras/últimas líneas de cada escena.
- [ ] Cada capítulo tiene hook entrada + hook salida
- [ ] No 2 escenas seguidas con mismo ritmo (alternar compresión/expansión)
- [ ] Stakes suben cada 3-4 capítulos
- [ ] Prota ACTÚA (no solo reacciona) en ≥ 70% escenas
- [ ] Diálogos tienen subtexto verificable
- [ ] No info-dumps > 2 párrafos

## FASE 3 — EMPAQUETADO (PIEL)

### Prompt principal (NotebookLM)
```
Eres un editor de Nobel + bestseller. Pulimenta la novela completa.

Fuentes: Saul Bellow advice, Bellow Nobel lecture, NowNovel Nobel tips, Self-editing guide (Tiffany Hawk), 4 stages editing.

Pasos:

1. VOZ NARRATIVA: Define la "firma" del narrador
   - Distancia psíquica (constante o variable controlada)
   - Léxico característico (50 palabras/giros propios)
   - Ritmo sintáctico (frases cortas/largas, fragmentación)
   - Aplica a TODO el manuscrito

2. PROFUNDIDAD TEMÁTICA (ADN Nobel):
   - Cada capítulo: ¿qué pregunta temática responde/plantea?
   - Símbolos recurrentes: 3-5 objetos/imágenes que evolucionan
   - Resonancia: Final recontextualiza inicio (circularidad)
   - Ambigüedad controlada: 2-3 cosas que el lector decide

3. POLISH LÍNEA A LÍNEA (4 pasadas):
   Pasada 1 — Claridad: Elimina ambigüedad no intencional
   Pasada 2 — Fuerza: Verbos fuertes, sustantivos precisos, cero adverbios -ly
   Pasada 3 — Musicalidad: Lee en voz alta, ajusta cadencia
   Pasada 4 — Consistencia: Nombres, fechas, detalles, voz

4. FORMATO EDITORIAL:
   - Metadatos: ISBN provisional, género BISAC, palabras, capítulos
   - Sinopsis 150 palabras + sinopsis 500 palabras
   - Carta de presentación (query letter) modelo
   - Primeras 3 capítulos + capítulo medio + final (muestra editorial)
```

### Entregables: `projects/{novela}/03-empaquetado/`
- `MANUSCRITO_FINAL.md` — Novela completa pulida
- `VOZ_NARRATIVA.md` — Guía de estilo del narrador
- `TEMAS_Y_SIMBOLOS.md` — Análisis temático
- `POLISH_LOG.md` — Qué se cambió en cada pasada
- `PAQUETE_EDITORIAL/` — Sinopsis, query letter, muestra, metadatos

### GATE 3 — Checklist Final
- [ ] Voz consistente 100% manuscrito
- [ ] Tema resuena sin ser didáctico
- [ ] Símbolos evolucionan (no decorativos)
- [ ] Cero typos, inconsistencias, errores gramaticales
- [ ] Formato estándar editorial (márgenes, fuente, sangrías)
- [ ] Paquete editorial completo

## Novela Gráfica (Diferenciador)

Templates en `skills/nobel-bestseller-engine/templates/novel-graphic/`:
- `script.md` — Guion panelizado (regla amnesia IA: cada panel autocontenido)
- `panel.md` — Panel individual (descripción visual 50-80 palabras + voz en off + plano cámara)
- `character-sheet.md` — Hoja personaje visual (4 cuerpo completo + 3 retratos, iluminación neutra)
- `style-guide.md` — 20 estilos visuales (Manga, Marvel, Mancha Negra, Cyberpunk, Ghibli, etc.)

Adapta Motor 4 (Novela Gráfica) del skill `content-prompt-motor`.

## Comandos de Uso (OpenCode)

```bash
# Cargar skill
opencode skill load nobel-bestseller-engine

# Fase 0 — Intake
> Ejecuta Fase 0 para "Mi Novela"
> Crea INTAKE.md y DIAGNOSTICO.md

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
projects/{novela}/
├── 00-intake/
├── 01-estructura/
├── 02-dramatizacion/
│   └── ESCENAS/
├── 03-empaquetado/
│   └── PAQUETE_EDITORIAL/
├── personajes/
├── capitulos/
├── timeline.md
└── DECISIONES.md
```

## Notas de Implementación

1. **Una fase a la vez.** No avanzar sin pasar el Gate.
2. **NotebookLM como oráculo.** Decisiones estructurales/stylísticas validadas contra fuentes.
3. **Iteración controlada.** Máx 2 vueltas por Gate. Si falla 2 veces → rediseñar intake.
3. **Checkpoint humano.** En cada Gate, el usuario aprueba antes de continuar.
4. **Memoria.** Guarda decisiones clave en `DECISIONES.md` para consistencia.