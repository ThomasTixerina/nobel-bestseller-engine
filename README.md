# Nobel-Bestseller Engine

Pipeline de escritura para novelas que combina **arquitectura de bestsellers** (estructura, ritmo, hooks, giros) con **profundidad temática y estilo literario de premios Nobel**.

## 🎯 ¿Qué hace?

Transforma una idea en novela lista para editorial en **4 fases secuenciales** con checkpoints de validación (Gates):

```
[IDEA] → FASE 0 INTAKE → FASE 1 ESTRUCTURA → FASE 2 DRAMATIZACIÓN → FASE 3 EMPAQUETADO → [NOVELA LISTA]
```

- **Fase 0**: Diagnóstico + selección de fuentes prioritarias
- **Fase 1**: Esqueleto completo (9 beats, 27 micro-beats, arcos, giros, timeline, mapa temático)
- **Fase 2**: Carne escena por escena (hooks, subtexto, sensorial, ritmo alternado)
- **Fase 3**: Piel final (voz narrativa, símbolos, polish 4 pasadas, paquete editorial)

## 🧠 Base de Conocimiento

Usa **NotebookLM** como oráculo central con **51 fuentes curadas**:

| Categoría | Fuentes | Autores/Origen |
|-----------|---------|----------------|
| **Bestseller Structure** | 12 | Bookfox, Jerry Jenkins, Jeff Goins, Christopher Ategeka, Brandon Sanderson |
| **Nobel Depth** | 8 | David Rogers, NowNovel, Saul Bellow, Brandon Sanderson |
| **Craft & Scene** | 6 | Ellen Brock, Diana P. Morales (Regla 3), Tiffany Hawk |
| **Publishing** | 4 | Lulu, Universidad de Sevilla, EDIUNC, Aula Creactiva |
| **AI Tools** | 6 | Microsoft Copilot, myStylus, Sonix (reviews 2025/2026) |

## 📚 Soporte Dual: Novela Escrita + Novela Gráfica

| Elemento | Novela Escrita | Novela Gráfica |
|----------|----------------|----------------|
| **Unidad** | Escena | Panel |
| **Template** | `scene.md` | `panel.md` (regla amnesia IA) |
| **Salida** | Prosa | Guion + descripciones visuales autocontenidas |
| **Estilos** | Voz narrativa | 20 estilos visuales (Manga, Marvel, Mancha Negra, etc.) |
| **Prompts** | Redacción | Generación imagen (Seedance, Kling, Nano Banana, Veo) |

## 🚀 Instalación Rápida

### OpenCode CLI / IDE
```bash
# Opción A: Copia directa (global)
cp -r skills/nobel-bestseller-engine ~/.config/opencode/skills/

# Opción B: npx skills (cross-platform)
npx skills add tu-usuario/nobel-bestseller-engine --skill nobel-bestseller-engine -a opencode
```

### Antigravity CLI
```bash
# Global
cp -r skills/nobel-bestseller-engine ~/.gemini/antigravity-cli/skills/

# Proyecto
cp -r skills/nobel-bestseller-engine .agents/skills/
```

### Antigravity IDE
```bash
# Global
cp -r skills/nobel-bestseller-engine ~/.gemini/config/skills/

# Workspace
cp -r skills/nobel-bestseller-engine .agents/skills/
```

**Verificar:** En OpenCode escribe `> skill nobel-bestseller-engine` / En Antigravity: `/skills` o "What skills are available?"

## 📖 Uso Básico

```bash
# 1. Cargar skill
opencode skill load nobel-bestseller-engine

# 2. Fase 0 - Intake (guiado)
> Ejecuta Fase 0 para "Mi Novela"
# → Crea INTAKE.md → DIAGNOSTICO.md con estructura recomendada

# 3. Fase 1 - Estructura
> Ejecuta Fase 1 usando INTAKE.md
# → 9 beats, 27 micro-beats, arcos, giros, timeline, mapa temático
# → Valida Gate 1 (9 criterios)

# 4. Fase 2 - Dramatización
> Ejecuta Fase 2 beat por beat
# → Escenas en ESCENAS/ con hooks, subtexto, sensorial, ritmo
# → Valida Gate 2 (lectura en frío)

# 5. Fase 3 - Empaquetado
> Ejecuta Fase 3 sobre manuscrito completo
# → Voz, símbolos, polish 4 pasadas, paquete editorial
# → Valida Gate 3 (checklist final)
```

## 📁 Estructura del Repositorio

```
nobel-bestseller-engine/
├── SKILL.md                      ← Manifiesto principal (este archivo)
├── README.md                     ← Esta documentación
├── LICENSE                       ← MIT
├── .github/workflows/validate-skill.yml
├── .opencode/INSTALL.md           ← Instrucciones OpenCode
├── .agents/INSTALL.md             ← Instrucciones Antigravity
├── skills/nobel-bestseller-engine/ ← Para npx skills (cross-platform)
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

## 🔧 Scripts Incluidos

| Script | Función |
|--------|---------|
| `export-notebooklm.py` | Exporta 51 fuentes de NotebookLM → `references/` |
| `validate-gates.py` | Verifica checklists Gates 1/2/3 automáticamente |
| `wordcount.py` | Estadísticas de palabras/proyecto |

## 📋 Gates de Validación

| Gate | Fase | Qué Valida | Si Falla |
|------|------|------------|----------|
| **Gate 0** | Intake | Intake completo + diagnóstico coherente | Re-llenar INTAKE |
| **Gate 1** | Estructura | 9 beats + 27 micro-beats + arcos + giros + timeline + tema | Re-hacer Fase 1 (máx 2 vueltas) |
| **Gate 2** | Dramatización | Lectura en frío: hooks, ritmo, agencia prota ≥70%, subtexto 100% | Re-escribir escenas problemáticas (máx 1 por cap) |
| **Gate 3** | Empaquetado | Voz 100% consistente + tema resuelto + 0 typos + paquete editorial | Re-hacer pasada específica |

## 📖 Documentación Adicional

- [QUICKSTART.md](docs/QUICKSTART.md) — Inicio en 5 minutos
- [PHASE_GUIDE.md](docs/PHASE_GUIDE.md) — Guía detallada por fase
- [GENRE_GUIDES.md](docs/GENRE_GUIDES.md) — Thriller, Literary, Fantasy, Romance, Gráfica
- [FAQ.md](docs/FAQ.md) — Preguntas frecuentes

## 🤝 Contribuir

1. Fork del repo
2. Crea rama `feature/mejora`
3. Commit con mensaje convencional (`feat:`, `fix:`, `docs:`)
4. Pull Request

## 📄 Licencia

MIT — Libre para uso personal y comercial. Ver [LICENSE](LICENSE).

## 👨‍💻 Autor

**Thomas Tixerina** — Creador del pipeline Nobel-Bestseller Engine

---

**¿Listo para escribir tu novela?** Instala el skill y ejecuta `Fase 0`.