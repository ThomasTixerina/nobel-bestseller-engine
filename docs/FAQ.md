# FAQ — Nobel-Bestseller Engine

---

## Instalación y Configuración

### ¿Dónde se instala el skill?

| Plataforma | Ruta Global | Ruta Proyecto |
|------------|-------------|---------------|
| **OpenCode** | `~/.config/opencode/skills/nobel-bestseller-engine/` | `.opencode/skills/nobel-bestseller-engine/` |
| **Antigravity CLI** | `~/.gemini/antigravity-cli/skills/nobel-bestseller-engine/` | `.agents/skills/nobel-bestseller-engine/` |
| **Antigravity IDE** | `~/.gemini/config/skills/nobel-bestseller-engine/` | `.agents/skills/nobel-bestseller-engine/` |
| **npx skills (universal)** | `~/.agents/skills/nobel-bestseller-engine/` | — |

### ¿Cómo verifico que está instalado?

- **OpenCode:** `> skill nobel-bestseller-engine` → carga el skill
- **Antigravity CLI:** `/skills` → lista skills disponibles
- **Antigravity IDE:** Pregunta "What skills are available?"

### El skill no aparece. ¿Qué hago?

1. Verifica que la carpeta se llame exactamente `nobel-bestseller-engine`
2. Verifica que dentro haya un archivo `SKILL.md` (mayúsculas)
3. Reinicia la aplicación (OpenCode / Antigravity)
4. Revisa permisos: `chmod -R 755 ~/.config/opencode/skills/nobel-bestseller-engine/`

---

## Uso Básico

### ¿Necesito NotebookLM obligatoriamente?

**No es obligatorio** pero **altamente recomendado**. El skill funciona sin él (usa plantillas y prompts internos), pero con NotebookLM:
- Accedes a 51 fuentes curadas (bestsellers + Nobel + craft + publishing + IA)
- Puedes validar Gates contra fuentes reales
- Investigación contextual durante cualquier fase

### ¿Cómo configuro NotebookLM?

1. Abre `notebooklm.google.com` en tu navegador
2. Busca el cuaderno **"Asistente de Escritura de una Novela paso a paso"**
3. Copia su ID de la URL: `https://notebooklm.google.com/notebook/12123e71-9886-408d-ad24-f3998c5d9478`
4. El skill usa ese ID por defecto (configurable en `metadata.notebooklm-notebook-id`)

### ¿Puedo usar mi propio cuaderno NotebookLM?

Sí. Cambia `metadata.notebooklm-notebook-id` en `SKILL.md` por tu notebook ID, o exporta tus fuentes con `python scripts/export-notebooklm.py` y úsalas localmente desde `references/`.

---

## Flujo de Trabajo (4 Fases)

### ¿Puedo saltarme fases?

**No.** El pipeline es secuencial por diseño:
- Fase 0 diagnostica → Fase 1 estructura sobre ese diagnóstico
- Fase 1 estructura → Fase 2 dramatiza esa estructura
- Fase 2 escenas → Fase 3 pule esas escenas

Saltar fases = estructura incoherente, escenas sueltas, polish sin base.

### ¿Qué pasa si fallo un Gate?

| Gate | Qué hacer |
|------|-----------|
| **Gate 0** | Re-llenar `INTAKE.md` con más especificidad |
| **Gate 1** | Re-ejecutar Fase 1 con feedback específico (máx 2 vueltas) |
| **Gate 2** | Re-escribir solo escenas problemáticas (máx 1 por capítulo) |
| **Gate 3** | Re-hacer solo la pasada que falla (claridad / fuerza / música / consistencia) |

**Regla:** Máx 2 iteraciones por Gate. Si falla 2 veces → rediseñar Intake (Fase 0).

### ¿Cuánto tarda cada fase?

| Fase | Tiempo típico (novela 80-100k palabras) |
|------|------------------------------------------|
| **Fase 0** | 30-60 min (entrevista guiada) |
| **Fase 1** | 2-4 horas (estructura completa) |
| **Fase 2** | 20-40 horas (escena por escena, iterativo) |
| **Fase 3** | 10-20 horas (4 pasadas + paquete editorial) |

**Total estimado:** 32-65 horas de trabajo asistido por IA.

### ¿Puedo trabajar en paralelo?

**Fases:** No (secuencial).
**Dentro de Fase 2:** Sí, puedes escribir escenas fuera de orden si tienes clara la estructura, pero el Gate 2 requiere lectura en frío secuencial.

---

## Novela Gráfica

### ¿Es un skill separado?

**No.** Está integrado. Al iniciar dices: *"Quiero novela gráfica estilo Manga"* y el skill:
- Usa templates `novel-graphic/` (`panel.md`, `script.md`, `character-sheet.md`, `style-guide.md`)
- Aplica **Regla Amnesia IA**: cada panel autocontenido
- Incluye 20 estilos visuales + prompts para Seedance/Kling/Nano Banana/Veo
- Genera planilla personaje (4 cuerpo completo + 3 retratos)

### ¿Necesito saber dibujar?

**No.** El skill genera:
1. Guion panelizado con descripciones visuales autocontenidas
2. Planilla personaje para consistencia (Meta AI / Nano Banana 2 → 0 créditos)
3. Prompts técnicos listos para copiar/pegar en Seedance, Kling, Nano Banana, Veo
4. Guía de estilo visual (paleta, convenciones, tipografía)

### ¿Cuánto cuesta generar los assets?

| Herramienta | Costo | Notas |
|-------------|-------|-------|
| **Meta AI** | Gratis | Imagen referencia + planilla personaje |
| **Nano Banana 2 (Google Flow)** | 0 créditos | Planilla personaje |
| **BO31 (Flow)** | 20 créditos/video | 50 gratis/día |
| **Seedance / Kling / Veo** | Según plataforma | Prompts generados por skill |

---

## Personalización

### ¿Puedo cambiar la estructura base (3 actos, 9 beats)?

Sí. En Fase 1, el diagnóstico puede recomendar: 5 actos, Viaje del Héroe, Save the Cat, Kishotenketsu, Caja china, Espiral. El prompt de Fase 1 se adapta.

### ¿Puedo añadir mis propias fuentes a NotebookLM?

Sí. Añade PDFs, URLs, textos a tu cuaderno NotebookLM. El skill los usará automáticamente en consultas.

### ¿Puedo modificar los templates de escena/capítulo?

Sí. Edita `skills/nobel-bestseller-engine/templates/novel-written/scene.md` o `chapter.md`. Tus cambios persisten en tu instalación local.

### ¿Cómo añado un nuevo género a GENRE_GUIDES.md?

Edita `docs/GENRE_GUIDES.md` siguiendo el formato de tabla existente. El skill lo leerá dinámicamente.

---

## Troubleshooting

| Problema | Causa probable | Solución |
|----------|----------------|----------|
| "Skill not found" | Nombre carpeta ≠ `name` en SKILL.md | Renombra carpeta a `nobel-bestseller-engine` |
| Frontmatter error | YAML malformado en SKILL.md | Valida con `yamllint SKILL.md` |
| NotebookLM no responde | Tokens expirados | Ejecuta `notebooklm-mcp-auth` de nuevo |
| Gates no validan | Archivos en ruta equivocada | Verifica `projects/{novela}/01-estructura/` etc. |
| Prompts muy largos | Contexto excedido | Divide en sub-prompts; usa `references/` como contexto |

---

## Soporte y Comunidad

- **Issues:** [GitHub Issues](https://github.com/ThomasTixerina/nobel-bestseller-engine/issues)
- **Discusiones:** [GitHub Discussions](https://github.com/ThomasTixerina/nobel-bestseller-engine/discussions)
- **Email:** thomastijerina@gmail.com

---

## Roadmap (v1.1+)

- [ ] Web UI para visualizar estructura / timeline / ritmo
- [ ] Integración directa con Scrivener / Obsidian / Notion
- [ ] Export a .docx / .epub / .pdf listo para imprenta
- [ ] Modo colaborativo (co-autor IA + humano tiempo real)
- [ ] Marketplace de plantillas de género comunitarias