---
name: skill-creator
description: Create new Agent Skills with standardized structure. Use when the user wants to create, scaffold, or set up a new skill, or when starting a new agentic capability.
---

# Skill Creator

Automates the creation of new Agent Skills following the `.agent/` architecture best practices.

## Quick Start

```bash
python .agent/skills/custom/skill-creator/scripts/scaffold_skill.py \
  --name "my-new-skill" \
  --description "Brief description of what this skill does"
```

## When to Use

- Creating a new Agent Skill from scratch
- Scaffolding skill structure with proper templates
- Ensuring new skills follow established conventions

## Instructions

### Step 1: Gather Requirements

Ask the user:
1. **Skill name**: What should this skill be called? (kebab-case, e.g., `lead-scraper`)
2. **Description**: What does it do and when should it be used?
3. **Category**: Is this `custom/` (user-created) or should it go in a subfolder (e.g., `custom/Laurine/`)?
4. **Scripts needed**: Will this skill need Python scripts?

### Step 2: Run the Scaffold Script

```bash
python .agent/skills/custom/skill-creator/scripts/scaffold_skill.py \
  --name "skill-name" \
  --description "Description of the skill" \
  --category "custom"  # or "custom/Subfolder"
```

This creates:
```
.agent/skills/custom/skill-name/
├── SKILL.md          # Main instruction file
└── scripts/          # Skill-specific scripts (empty)
```

### Step 3: Customize SKILL.md

Edit the generated `SKILL.md` to add:
- Detailed instructions for the agent
- Quick start examples
- Requirements and dependencies
- Edge cases and error handling

### Step 4: Add Scripts (if needed)

Create Python scripts in the `scripts/` folder. Use this boilerplate for path resolution:

```python
#!/usr/bin/env python3
"""
[Script description]
"""
from pathlib import Path
import sys

# Path resolution - find .agent root
SCRIPT_DIR = Path(__file__).resolve().parent  # .agent/skills/custom/[name]/scripts
SKILL_ROOT = SCRIPT_DIR.parent                 # .agent/skills/custom/[name]
AGENT_ROOT = SCRIPT_DIR.parents[3]             # .agent/

# Add execution utilities to path
sys.path.insert(0, str(AGENT_ROOT / "shared" / "execution"))

# Load environment
from dotenv import load_dotenv
load_dotenv(AGENT_ROOT / "config" / "credentials" / ".env")

# Your code here...
```

### Step 5: Validate

Check the generated skill:
- [ ] `name` in frontmatter matches directory name (kebab-case)
- [ ] `description` includes WHAT it does AND WHEN to use it
- [ ] `description` is < 1024 characters
- [ ] Instructions are clear and actionable
- [ ] Scripts use correct path resolution

## Naming Conventions

| Element | Convention | Example |
|---------|------------|---------|
| Skill folder | kebab-case | `invoice-creator` |
| SKILL.md name field | kebab-case | `invoice-creator` |
| Python scripts | snake_case | `generate_invoice.py` |
| Shared utilities | snake_case | `read_sheet.py` |

## Skill Structure Patterns

### Minimal Skill (no scripts)
```
skill-name/
└── SKILL.md
```

### Standard Skill (with scripts)
```
skill-name/
├── SKILL.md
└── scripts/
    └── main_script.py
```

### Complex Skill (with resources)
```
skill-name/
├── SKILL.md
├── scripts/
│   ├── main_script.py
│   └── helper.py
├── templates/
│   └── template.typ
└── data/
    └── config.json
```

## Best Practices

1. **One skill = one capability**: Keep skills focused
2. **Self-contained**: Put skill-specific scripts IN the skill folder
3. **Shared utilities**: Only truly reusable code goes in `shared/execution/`
4. **Descriptive names**: Make folder/file names self-explanatory
5. **Self-annealing**: Include error handling and use tools to find docs when stuck

## Output

The scaffold script generates:
1. Skill folder in `.agent/skills/[category]/[name]/`
2. Template `SKILL.md` with proper frontmatter
3. Empty `scripts/` directory for Python scripts
