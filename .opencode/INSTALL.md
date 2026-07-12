# Installing Nobel-Bestseller Engine for OpenCode

## Prerequisites
- [OpenCode](https://opencode.ai) installed

## Installation

### Method 1: Direct Copy (Recommended)

```bash
# Global (available in all projects)
cp -r skills/nobel-bestseller-engine ~/.config/opencode/skills/

# Or project-specific
cp -r skills/nobel-bestseller-engine .opencode/skills/
```

### Method 2: npx skills (Cross-platform)

```bash
npx skills add ThomasTixerina/nobel-bestseller-engine --skill nobel-bestseller-engine -a opencode
```

## Verification

Restart OpenCode, then ask:
> "What skills are available?"

You should see `nobel-bestseller-engine` listed.

## Usage

```bash
# Load skill
opencode skill load nobel-bestseller-engine

# Start writing
> Ejecuta Fase 0 para "Mi Novela"
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Skill not found | Verify `SKILL.md` exists in `~/.config/opencode/skills/nobel-bestseller-engine/` |
| Permission denied | Check `opencode.json` skill permissions |
| Not loading | Restart OpenCode after installation |

## Updating

```bash
cd ~/.config/opencode/skills/nobel-bestseller-engine && git pull
# Or re-copy the updated skill folder
```