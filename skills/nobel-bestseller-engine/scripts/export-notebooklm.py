# export-notebooklm.py

```python
#!/usr/bin/env python3
"""
Exporta las 51 fuentes del NotebookLM "Asistente de Escritura de una Novela paso a paso"
a archivos Markdown en skills/nobel-bestseller-engine/references/

Requiere: notebooklm-mcp autenticado (notebooklm-mcp-auth ejecutado)
"""

import json
import os
import subprocess
from pathlib import Path

NOTEBOOK_ID = "12123e71-9886-408d-ad24-f3998c5d9478"
OUTPUT_DIR = Path(__file__).parent.parent / "references"

CATEGORY_MAP = {
    "bestsellers": [
        "09aea82f-d704-4f2a-be0b-1d312503368b",  # 12 Steps Bestselling Novel (Bookfox)
        "ee78cdc7-93f3-4a80-942c-a4d43942de3e",  # 23 Steps Bestseller (Jerry Jenkins)
        "30",  # How to Write a Bestseller (Jeff Goins)
        "48",  # Simple Author Writing Tips (Kinetic Digital)
        "49",  # From Concept to Bestseller (Christopher Ategeka)
        "72b786a8-75d7-4114-9380-16f93f77ff8f",  # Guía pro estructuración
    ],
    "nobel": [
        "68bf5d96-b00b-4484-a703-bc0c8ebda958",  # 20 Tips Nobel Winner
        "1cef3625-c327-43dd-b75f-ce105df085bb",  # 8 Tips Nobel Authors (NowNovel)
        "43",  # Saul Bellow Advice
        "7e033d56-1622-4292-a1b1-f5492488aa41",  # Sanderson Story Structures
        "81fda79e-a514-4b12-8020-547c5c25188a",  # Sanderson Character Creation
    ],
    "craft": [
        "27",  # Ellen Brock (editing)
        "46",  # Regla de 3 (Diana P. Morales)
        "44",  # Self-editing guide (Tiffany Hawk)
        "29",  # Four Stages Book Editing
        "28",  # Fases proceso editorial
        "24",  # Cómo escribir con 5 sentidos
    ],
    "publishing": [
        "21",  # 6 Steps Create Print Book (Lulu)
        "40",  # Proceso edición libro (EDIUNC)
        "39",  # Maquetar libro (Aula Creactiva)
        "41",  # Qué es maquetación
    ],
    "ai_tools": [
        "35",  # 10 mejores IA escribir 2026
        "36",  # 5 mejores IA escribir 2025 (Sonix)
        "37",  # 5 mejores IA literatura 2026 (Sonix)
        "33",  # AI grammar writing tools (Microsoft)
        "45",  # Transform Creative Writing with AI (Microsoft)
        "2b34cbbd-fce5-4a30-9196-4cc7467d50c4",  # Usar IA para escribir (Literautas)
    ]
}

def get_notebook_sources():
    """Obtiene lista de fuentes del notebook via notebooklm_mcp"""
    # Usar notebooklm_notebook_get para obtener todas las fuentes
    result = subprocess.run([
        "python", "-c",
        f"""
import json
import sys
sys.path.insert(0, '{os.path.expanduser("~/.local/lib/python3.11/site-packages")}')
from notebooklm_mcp.server import notebook_get
result = notebook_get('{NOTEBOOK_ID}')
print(json.dumps(result))
"""
    ], capture_output=True, text=True)
    return json.loads(result.stdout)

def export_source(source_id, category, title):
    """Exporta una fuente individual a markdown"""
    # Usar notebooklm_source_get_content
    result = subprocess.run([
        "python", "-c",
        f"""
import json
import sys
sys.path.insert(0, '{os.path.expanduser("~/.local/lib/python3.11/site-packages")}')
from notebooklm_mcp.server import source_get_content
result = source_get_content('{source_id}')
print(json.dumps(result))
"""
    ], capture_output=True, text=True)
    
    data = json.loads(result.stdout)
    content = data.get("content", "")
    
    # Sanitizar título para filename
    safe_title = "".join(c if c.isalnum() or c in "-_" else "_" for c in title)[:100]
    filename = f"{source_id}_{safe_title}.md"
    filepath = OUTPUT_DIR / category / filename
    
    filepath.parent.mkdir(parents=True, exist_ok=True)
    
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(f"# {title}\n\n")
        f.write(f"**Source ID:** {source_id}\n")
        f.write(f"**Category:** {category}\n")
        f.write(f"**Notebook:** Asistente de Escritura de una Novela paso a paso\n")
        f.write(f"**Notebook ID:** {NOTEBOOK_ID}\n\n")
        f.write("---\n\n")
        f.write(content)
    
    print(f"  ✓ {filepath.name}")

def main():
    print(f"Exportando fuentes de NotebookLM a {OUTPUT_DIR}...")
    
    # Crear directorios de categorías
    for cat in CATEGORY_MAP:
        (OUTPUT_DIR / cat).mkdir(parents=True, exist_ok=True)
    
    # Exportar cada fuente por categoría
    for category, source_ids in CATEGORY_MAP.items():
        print(f"\n📁 {category.upper()}:")
        for sid in source_ids:
            # Obtener título real via notebooklm_source_describe
            result = subprocess.run([
                "python", "-c",
                f"""
import json, sys
sys.path.insert(0, '{os.path.expanduser("~/.local/lib/python3.11/site-packages")}')
from notebooklm_mcp.server import source_describe
result = source_describe('{sid}')
print(json.dumps(result))
"""
            ], capture_output=True, text=True)
            
            desc = json.loads(result.stdout)
            title = desc.get("title", f"source_{sid}")
            
            export_source(sid, category, title)
    
    # Generar sources.md maestro
    master_path = OUTPUT_DIR / "sources.md"
    with open(master_path, "w", encoding="utf-8") as f:
        f.write("# Fuentes Maestras — Nobel-Bestseller Engine\n\n")
        f.write(f"**Notebook:** Asistente de Escritura de una Novela paso a paso  \n")
        f.write(f"**ID:** {NOTEBOOK_ID}  \n")
        f.write(f"**Total fuentes:** 51  \n\n")
        
        for category, source_ids in CATEGORY_MAP.items():
            f.write(f"## {category.title()}\n\n")
            for sid in source_ids:
                f.write(f"- `{sid}` — [archivo]({category}/{sid}_*.md)\n")
            f.write("\n")
    
    print(f"\n✅ Exportación completa. Maestro: {master_path}")

if __name__ == "__main__":
    main()
```