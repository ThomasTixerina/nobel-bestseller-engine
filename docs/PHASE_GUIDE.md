# PHASE GUIDE — Guía Detallada por Fase

---

## FASE 0 — INTAKE & DIAGNÓSTICO

### Objetivo
Convertir una idea vaga en un diagnóstico estructurado con estructura recomendada, riesgos y fuentes prioritarias.

### Inputs Requeridos (INTAKE.md)
| Campo | Qué poner | Ejemplo |
|-------|-----------|---------|
| Título provisional | Nombre trabajo | "Taxista a Dentista" |
| Género principal | thriller / literary / fantasy / romance / historical / híbrido | "Literary / Coming-of-age adulto" |
| Subgénero / tonos | realismo sucio, humor oscuro, redención, clase social | |
| Logline | 1 frase, <25 palabras | "Un taxista analfabeto de 40 años decide ser dentista para ganar el respeto de su hija, pero el sistema educativo y su pasado lo obligan a elegir entre el título y la dignidad." |
| Premisa | 3 frases: situación → complicación → stakes | |
| Protagonista | nombre, edad, herida, deseo, mentira, necesidad, miedo, habilidad, defecto | |
| Antagonista | nombre/naturaleza, objetivo, filosofía opuesta, ventaja inicial | |
| Tema central | Pregunta dramática + tesis + antítesis + síntesis | |
| Referencias usuario | 3-5 novelas "suenan a lo que quiero" + qué admiras | |
| Métricas objetivo | palabras, capítulos, deadline | |

### Proceso
1. Usuario rellena `INTAKE.md` (guiado por preguntas interactivas)
2. Skill consulta NotebookLM: *"Analiza esta intake y sugiere 3 estructuras maestras compatibles"*
3. Verifica fuentes en NotebookLM — agrega faltantes si necesario
4. Genera `DIAGNOSTICO.md` con:
   - Estructura recomendada (3 actos / 5 actos / Viaje héroe / Save the Cat / Kishotenketsu / Caja china / Espiral)
   - Justificación (género + referencias + tema)
   - Puntos de riesgo identificados
   - Fuentes prioritarias por fase
5. Genera `REFERENCIAS_SELECCIONADAS.md` (análisis 1 página por novela referencia)

### Gate 0 — Criterios
- [ ] Todos los campos obligatorios rellenos
- [ ] Logline + Premisa claros y específicos
- [ ] Protagonista tiene Herida + Mentira + Deseo + Necesidad
- [ ] Tema genera 3 preguntas dramáticas
- [ ] 3-5 referencias con notas concretas
- [ ] Diagnóstico coherente aprobado por usuario

---

## FASE 1 — ESTRUCTURA (ESQUELETO)

### Objetivo
Construir arquitectura completa: actos, beats, arcos, giros, timeline, mapa temático.

### Prompt Principal (NotebookLM)
```
Eres un arquitecto de novelas bestseller con sensibilidad Nobel.
Basándote en:
- INTAKE.md del proyecto
- Fuentes: Bookfox 12 steps, Jerry Jenkins 23 steps, Sanderson Story Structures, Save the Cat
- Referencias del usuario

Genera:
1. ESTRUCTURA MAESTRA: 3 actos → 9 beats principales → 27 micro-beats
   Para cada beat: qué ocurre, quién cambia, qué info se revela, tensión (1-10)
2. ARCOS PERSONAJE: Prota (herida → mentira → verdad), Antag, 2-3 secundarios clave
3. SISTEMA GIROS: 3 mayores (act breaks) + 6-9 menores (pinch points, revelations)
4. TIMELINE: Cronología día a día + flashbacks/flashforwards marcados
5. MAPA TEMÁTICO: Tema central → 3 preguntas dramáticas → símbolos recurrentes

Formato: Markdown con tablas. Cada beat ejecutable (escena única o secuencia).
```

### Entregables: `projects/{novela}/01-estructura/`
- `ESTRUCTURA_MAESTRA.md` — 9 beats + 27 micro-beats
- `ARCOS_PERSONAJE.md` — Fichas completas
- `GIROS.md` — Tabla giros mayores/menores
- `TIMELINE.md` — Cronología visual
- `MAPA_TEMATICO.md` — Temas, preguntas, símbolos

### Gate 1 — Checklist (9 criterios obligatorios)
- [ ] 9 beats cubren: Hook, Inciting Incident, Plot Point 1, Midpoint, Plot Point 2, Climax, Resolution
- [ ] Protagonista: Herida → Mentira → Verdad → Acción final (arco completo)
- [ ] Cada acto tiene escalada de stakes
- [ ] 3 giros mayores cambian dirección (no solo complican)
- [ ] Timeline coherente (sin agujeros, flashbacks justificados)
- [ ] Tema emerge orgánicamente de conflictos
- [ ] Antagonista tiene filosofía opuesta clara
- [ ] 27 micro-beats ejecutables (cada uno = 1 escena o secuencia)
- [ ] Subtramas tienen sus propios beats y se entrelazan en giros mayores

**Si falla:** Regresar a prompt con feedback específico. Máx 2 iteraciones.

---

## FASE 2 — DRAMATIZACIÓN (CARNE)

### Objetivo
Convertir cada beat en escenas vivas: muestra no cuentes, diálogo con subtexto, ritmo controlado.

### Prompt Principal (NotebookLM)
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

### Gate 2 — Lectura en Frío (Pacing)
**Método:** Leer SOLO `CAPITULOS.md` + primeras/últimas líneas de cada escena.

**Checklist:**
- [ ] Cada capítulo tiene hook entrada + hook salida
- [ ] No 2 escenas seguidas con mismo ritmo (alternar Expandir/Comprimir)
- [ ] Tensión curva ascendente con valles estratégicos (no meseta > 3 caps)
- [ ] Protagonista ACTÚA (meta concreta) en ≥ 70% escenas
- [ ] Diálogos: subtexto presente en 100% intercambios clave
- [ ] No info-dumps > 2 párrafos (integrados en acción/diálogo)
- [ ] Símbolos recurrentes aparecen cada 3-4 escenas
- [ ] Voz narrativa consistente (checar léxico, ritmo sintáctico, distancia)

**Si falla:** Re-escribir escenas problemáticas. Máx 1 iteración por capítulo.

---

## FASE 3 — EMPAQUETADO (PIEL)

### Objetivo
Voz narrativa distintiva, profundidad temática, polish línea a línea, formato editorial.

### Prompt Principal (NotebookLM)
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

### Gate 3 — Checklist Final (Todos obligatorios)
- [ ] Voz consistente 100% manuscrito (chequeo aleatorio 10 páginas)
- [ ] Tema resuena sin ser didáctico
- [ ] Símbolos evolucionan (no decorativos)
- [ ] Cero typos, inconsistencias, errores gramaticales
- [ ] Formato estándar editorial (márgenes, fuente, sangrías)
- [ ] Paquete editorial completo

---

## Notas de Implementación

1. **Una fase a la vez.** No avanzar sin pasar el Gate.
2. **NotebookLM = oráculo.** Decisiones estructurales/stylísticas validadas contra fuentes.
3. **Iteración controlada.** Máx 2 vueltas por Gate. Si falla 2 veces → rediseñar intake.
3. **Checkpoint humano.** En cada Gate, usuario aprueba antes de continuar.
4. **Memoria.** `DECISIONES.md` registra todo para consistencia.