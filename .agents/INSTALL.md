# Installing Nobel-Bestseller Engine for Antigravity

## Prerequisites
- Antigravity / Antigravity CLI / Antigravity IDE installed

## Installation

### Global (all projects)
```bash
# Antigravity CLI
cp -r skills/nobel-bestseller-engine ~/.gemini/antigravity-cli/skills/

# Antigravity IDE
cp -r skills/nobel-bestseller-engine ~/.gemini/config/skills/
```

### Workspace/Project-specific
```bash
# In your project root
cp -r skills/nobel-bestseller-engine .agents/skills/
```

### npx skills (Cross-platform)
```bash
npx skills add ThomasTixerina/nobel-bestseller-engine --skill nobel-bestseller-engine -a antigravity-cli -a antigravity
```

## Verification

**Antigravity CLI:** Run `/skills` — should list `nobel-bestseller-engine`

**Antigravity IDE:** Ask "What skills are available?"

## Usage

Once installed, the agent auto-detects intent. Just say:
> "Quiero escribir una novela thriller histórico"

The skill loads automatically. Then:
> "Ejecuta Fase 0"

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Skill not discovered | Verify folder structure: `.agents/skills/nobel-bestseller-engine/SKILL.md` |
| WSL2 path issues | Install in Linux filesystem, not `/mnt/c/` |
| Not auto-loading | Check description in SKILL.md is descriptive for intent matching |

## Updating
```bash
cd ~/.gemini/antigravity-cli/skills/nobel-bestseller-engine && git pull
# Or re-copy the updated folder
```