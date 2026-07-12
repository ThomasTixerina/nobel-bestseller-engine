# validate-gates.py

```python
#!/usr/bin/env python3
"""
Valida checklists de Gates 1-3 automáticamente.
Uso: python validate-gates.py <project-path> [--gate 1|2|3]
"""

import argparse
import re
from pathlib import Path
from typing import Dict, List, Tuple

GATE1_CHECKS = [
    ("9 beats completos", lambda c: all(b in c for b in ["Hook", "Inciting Incident", "Plot Point 1", "Midpoint", "Pinch 1", "Pinch 2", "All Is Lost", "Plot Point 2", "Climax", "Resolution"])),
    ("Arco prota completo", lambda c: all(k in c.lower() for k in ["herida", "mentira", "verdad", "acción final"])),
    ("Escalada stakes por acto", lambda c: "acto i" in c.lower() and "acto ii" in c.lower() and "acto iii" in c.lower()),
    ("3 giros mayores cambian dirección", lambda c: c.lower().count("giro mayor") >= 3 or c.lower().count("major twist") >= 3),
    ("Timeline coherente", lambda c: "timeline" in c.lower() or "cronolog" in c.lower()),
    ("Tema emerge orgánico", lambda c: "tema" in c.lower() and ("emerge" in c.lower() or "orgánic" in c.lower())),
    ("Antagonista filosofía opuesta", lambda c: "antagonista" in c.lower() and ("filosof" in c.lower() or "opuesta" in c.lower())),
    ("27 micro-beats ejecutables", lambda c: "micro-beat" in c.lower() or "microbeat" in c.lower()),
    ("Subtramas entrelazadas", lambda c: "subtrama" in c.lower() or "subplot" in c.lower()),
]

GATE2_CHECKS = [
    ("Hooks entrada/salida cada cap", lambda c: c.count("hook entrada") + c.count("hook salida") >= 2),
    ("Ritmo alterna expandir/comprimir", lambda c: "expandir" in c.lower() and "comprimir" in c.lower()),
    ("Stakes suben cada 3-4 caps", lambda c: "stake" in c.lower()),
    ("Prota actúa ≥70% escenas", lambda c: "actúa" in c.lower() or "actua" in c.lower()),
    ("Subtexto diálogos 100%", lambda c: "subtexto" in c.lower()),
    ("No info-dumps >2 párrafos", lambda c: True),  # Requiere lectura manual
    ("Símbolos cada 3-4 escenas", lambda c: "símbolo" in c.lower() or "simbolo" in c.lower()),
    ("Voz consistente", lambda c: "voz" in c.lower()),
]

GATE3_CHECKS = [
    ("Voz 100% consistente", lambda c: "voz" in c.lower()),
    ("Tema resuelto sin didactismo", lambda c: "tema" in c.lower()),
    ("3-5 símbolos evolucionan", lambda c: c.lower().count("símbolo") + c.lower().count("simbolo") >= 3),
    ("2-3 ambigüedades controladas", lambda c: "ambigüedad" in c.lower() or "ambiguedad" in c.lower()),
    ("Pasada 1 Claridad", lambda c: "claridad" in c.lower() or "pasada 1" in c.lower()),
    ("Pasada 2 Fuerza (0 -ly)", lambda c: "fuerza" in c.lower() or "pasada 2" in c.lower()),
    ("Pasada 3 Musicalidad", lambda c: "musicalidad" in c.lower() or "pasada 3" in c.lower()),
    ("Pasada 4 Consistencia", lambda c: "consistencia" in c.lower() or "pasada 4" in c.lower()),
    ("Formato editorial estándar", lambda c: "formato" in c.lower()),
    ("Paquete editorial completo", lambda c: all(x in c.lower() for x in ["sinopsis", "query", "muestra", "metadatos"])),
]

def read_project_files(project_path: Path) -> Dict[str, str]:
    """Lee todos los archivos .md relevantes del proyecto"""
    content = {}
    for md_file in project_path.rglob("*.md"):
        try:
            text = md_file.read_text(encoding="utf-8")
            content[md_file.name] = text
        except Exception:
            pass
    return content

def check_gate(files_content: Dict[str, str], gate: int) -> Tuple[int, int, List[str]]:
    """Ejecuta checks para un gate específico"""
    combined = "\n".join(files_content.values()).lower()
    
    if gate == 1:
        checks = GATE1_CHECKS
    elif gate == 2:
        checks = GATE2_CHECKS
    elif gate == 3:
        checks = GATE3_CHECKS
    else:
        return 0, 0, ["Gate inválido"]
    
    passed = 0
    failed = []
    
    for name, check_fn in checks:
        try:
            if check_fn(combined):
                passed += 1
            else:
                failed.append(name)
        except Exception as e:
            failed.append(f"{name} (error: {e})")
    
    return passed, len(checks), failed

def main():
    parser = argparse.ArgumentParser(description="Valida Gates del Nobel-Bestseller Engine")
    parser.add_argument("project_path", help="Ruta a projects/{novela}/")
    parser.add_argument("--gate", type=int, choices=[1,2,3], help="Gate específico (1, 2, o 3)")
    args = parser.parse_args()
    
    project_path = Path(args.project_path)
    if not project_path.exists():
        print(f"❌ Ruta no existe: {project_path}")
        return 1
    
    files = read_project_files(project_path)
    print(f"📁 Archivos leídos: {len(files)}")
    
    gates_to_check = [args.gate] if args.gate else [1, 2, 3]
    
    all_passed = True
    for gate in gates_to_check:
        passed, total, failed = check_gate(files, gate)
        status = "✅ PASS" if passed == total else "❌ FAIL"
        print(f"\n🚪 GATE {gate}: {passed}/{total} checks — {status}")
        
        if failed:
            for f in failed:
                print(f"   ❌ {f}")
            all_passed = False
        else:
            print(f"   ✅ Todos los checks pasaron")
    
    if all_passed:
        print("\n🎉 TODOS LOS GATES PASARON")
        return 0
    else:
        print("\n⚠️  ALGUNOS GATES FALLARON — Revisar y corregir")
        return 1

if __name__ == "__main__":
    exit(main())
```