# wordcount.py

```python
#!/usr/bin/env python3
"""
Estadísticas de proyecto: palabras, capítulos, escenas, densidad diálogo.
Uso: python wordcount.py <project-path>
"""

import re
import sys
from pathlib import Path
from collections import Counter

def count_words(text: str) -> int:
    return len(re.findall(r'\b\w+\b', text))

def count_dialogue(text: str) -> Tuple[int, int]:
    """Retorna (palabras_en_diálogo, palabras_totales)"""
    dialogue_pattern = r'["\']([^"\']+)["\']'
    dialogues = re.findall(dialogue_pattern, text)
    dialogue_words = sum(count_words(d) for d in dialogues)
    total_words = count_words(text)
    return dialogue_words, total_words

def analyze_scenes(scenes_dir: Path) -> Dict:
    """Analiza archivos de escenas en ESCENAS/"""
    scenes = list(scenes_dir.glob("*.md"))
    total_scenes = len(scenes)
    total_words = 0
    total_dialogue_words = 0
    povs = Counter()
    
    for scene_file in scenes:
        try:
            text = scene_file.read_text(encoding="utf-8")
            words = count_words(text)
            total_words += words
            dw, _ = count_dialogue(text)
            total_dialogue_words += dw
            
            # Extraer POV del metadata
            pov_match = re.search(r'- \*\*POV:\*\* (.+)', text)
            if pov_match:
                povs[pov_match.group(1).strip()] += 1
        except Exception:
            pass
    
    return {
        "scenes": total_scenes,
        "words": total_words,
        "dialogue_words": total_dialogue_words,
        "dialogue_pct": round(total_dialogue_words / total_words * 100, 1) if total_words > 0 else 0,
        "povs": dict(povs),
        "avg_scene_words": round(total_words / total_scenes, 0) if total_scenes > 0 else 0
    }

def analyze_chapters(chapters_dir: Path) -> Dict:
    """Analiza capítulos en capitulos/"""
    chapters = list(chapters_dir.glob("*.md"))
    total_chapters = len(chapters)
    total_words = 0
    
    for ch_file in chapters:
        try:
            text = ch_file.read_text(encoding="utf-8")
            total_words += count_words(text)
        except Exception:
            pass
    
    return {
        "chapters": total_chapters,
        "words": total_words,
        "avg_chapter_words": round(total_words / total_chapters, 0) if total_chapters > 0 else 0
    }

def analyze_manuscript(manuscript_path: Path) -> Dict:
    """Analiza MANUSCRITO_FINAL.md"""
    try:
        text = manuscript_path.read_text(encoding="utf-8")
        words = count_words(text)
        dw, tw = count_dialogue(text)
        return {
            "words": words,
            "dialogue_words": dw,
            "dialogue_pct": round(dw / words * 100, 1) if words > 0 else 0,
            "chapters": len(re.findall(r'^## CAPÍTULO \d+', text, re.MULTILINE))
        }
    except Exception:
        return {}

def main():
    if len(sys.argv) < 2:
        print("Uso: python wordcount.py <project-path>")
        sys.exit(1)
    
    project_path = Path(sys.argv[1])
    if not project_path.exists():
        print(f"❌ Ruta no existe: {project_path}")
        sys.exit(1)
    
    print(f"📊 ESTADÍSTICAS PROYECTO: {project_path.name}")
    print("=" * 50)
    
    # Escenas
    scenes_dir = project_path / "02-dramatizacion" / "ESCENAS"
    if scenes_dir.exists():
        scenes = analyze_scenes(scenes_dir)
        print(f"\n🎬 ESCENAS ({scenes['scenes']} total):")
        print(f"   Palabras totales: {scenes['words']:,}")
        print(f"   Promedio por escena: {scenes['avg_scene_words']:,}")
        print(f"   Diálogo: {scenes['dialogue_words']:,} ({scenes['dialogue_pct']}%)")
        print(f"   POVs: {scenes['povs']}")
    
    # Capítulos
    chapters_dir = project_path / "capitulos"
    if chapters_dir.exists():
        chapters = analyze_chapters(chapters_dir)
        print(f"\n📚 CAPÍTULOS ({chapters['chapters']} total):")
        print(f"   Palabras totales: {chapters['words']:,}")
        print(f"   Promedio por capítulo: {chapters['avg_chapter_words']:,}")
    
    # Manuscrito final
    manuscript = project_path / "03-empaquetado" / "MANUSCRITO_FINAL.md"
    if manuscript.exists():
        ms = analyze_manuscript(manuscript)
        print(f"\n📖 MANUSCRITO FINAL:")
        print(f"   Palabras totales: {ms.get('words', 0):,}")
        print(f"   Diálogo: {ms.get('dialogue_words', 0):,} ({ms.get('dialogue_pct', 0)}%)")
        print(f"   Capítulos detectados: {ms.get('chapters', 0)}")
    
    # Resumen por fase
    print(f"\n📋 RESUMEN POR FASE:")
    for phase in ["00-intake", "01-estructura", "02-dramatizacion", "03-empaquetado"]:
        phase_dir = project_path / phase
        if phase_dir.exists():
            md_files = list(phase_dir.rglob("*.md"))
            total_w = 0
            for f in md_files:
                try:
                    total_w += count_words(f.read_text(encoding="utf-8"))
                except:
                    pass
            print(f"   {phase}: {len(md_files)} archivos, {total_w:,} palabras")

if __name__ == "__main__":
    import sys
    from typing import Tuple
    main()
```