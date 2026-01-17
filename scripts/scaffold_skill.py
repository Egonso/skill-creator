#!/usr/bin/env python3
"""
Scaffold a new Agent Skill with standardized structure.

Usage:
    python scaffold_skill.py --name "my-skill" --description "What it does"
    python scaffold_skill.py --name "my-skill" --description "What it does" --category "custom/Subfolder"
"""
import argparse
import re
from pathlib import Path
from datetime import datetime

# Path resolution
SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_ROOT = SCRIPT_DIR.parent
AGENT_ROOT = SCRIPT_DIR.parents[3]  # .agent/skills/custom/skill-creator/scripts -> .agent/


def validate_name(name: str) -> bool:
    """Validate skill name follows conventions."""
    # kebab-case: lowercase letters, numbers, hyphens only
    pattern = r'^[a-z0-9]+(-[a-z0-9]+)*$'
    if not re.match(pattern, name):
        return False
    if len(name) > 64:
        return False
    return True


def create_skill_md(name: str, description: str) -> str:
    """Generate SKILL.md content."""
    return f'''---
name: {name}
description: {description}
---

# {name.replace('-', ' ').title()}

Brief overview of what this skill does.

## Directory Structure

This skill is self-contained. All inputs, outputs, and resources are stored locally:

```
{name}/
├── SKILL.md         # This file - instructions and documentation
├── scripts/         # Python scripts for execution
├── input/           # Raw input data and context files
├── output/          # Generated results and deliverables
├── references/      # Documentation, API docs, examples
└── assets/          # Static assets (images, templates, etc.)
```

## Quick Start

```bash
# Example usage
python .agent/skills/custom/{name}/scripts/{name.replace('-', '_')}.py --help
```

## When to Use

- [Scenario 1]
- [Scenario 2]

## Instructions

### Step 1: [First Step]

Describe what to do first.

### Step 2: [Second Step]

Describe the next step.

## Input/Output Conventions

- **Input files**: Place in `input/` or specify via `--input` argument
- **Output files**: Written to `output/` by default, or specify via `--output`
- **External overrides**: Pass explicit paths to override defaults when needed

## Requirements

- Python 3.10+
- Dependencies: `pip install [packages]`

## Best Practices

- Keep all skill-specific data within this folder
- Use `output/` for all generated results
- Document any external dependencies in this file

## Edge Cases

- [What to do when X happens]
- [How to handle Y error]
'''


def create_template_script(name: str) -> str:
    """Generate a template Python script with correct path resolution."""
    return f'''#!/usr/bin/env python3
"""
[Description of what this script does]

Usage:
    python {name.replace('-', '_')}.py [arguments]
"""
import argparse
from pathlib import Path
import sys

# =============================================================================
# PATH RESOLUTION - Standard boilerplate for .agent skills
# =============================================================================
SCRIPT_DIR = Path(__file__).resolve().parent  # .agent/skills/custom/{name}/scripts
SKILL_ROOT = SCRIPT_DIR.parent                 # .agent/skills/custom/{name}
AGENT_ROOT = SCRIPT_DIR.parents[3]             # .agent/

# Skill-local directories (default locations for all I/O)
INPUT_DIR = SKILL_ROOT / "input"
OUTPUT_DIR = SKILL_ROOT / "output"

# Add shared execution utilities to path
sys.path.insert(0, str(AGENT_ROOT / "shared" / "execution"))

# Load environment variables
from dotenv import load_dotenv
load_dotenv(AGENT_ROOT / "config" / "credentials" / ".env")

# =============================================================================
# MAIN LOGIC
# =============================================================================

def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description="[Script description]")
    parser.add_argument(
        "--input", 
        type=str, 
        default=str(INPUT_DIR),
        help=f"Input file or directory (default: {{INPUT_DIR}})"
    )
    parser.add_argument(
        "--output", 
        type=str, 
        default=str(OUTPUT_DIR),
        help=f"Output directory (default: {{OUTPUT_DIR}})"
    )
    args = parser.parse_args()
    
    # Ensure output directory exists
    output_path = Path(args.output)
    output_path.mkdir(parents=True, exist_ok=True)
    
    print(f"SKILL_ROOT: {{SKILL_ROOT}}")
    print(f"INPUT_DIR:  {{args.input}}")
    print(f"OUTPUT_DIR: {{args.output}}")
    
    # Your logic here...
    # Example: result_file = output_path / "result.json"
    print("Script executed successfully!")


if __name__ == "__main__":
    main()
'''


def scaffold_skill(name: str, description: str, category: str = "custom") -> Path:
    """Create skill folder structure."""
    
    # Validate name
    if not validate_name(name):
        raise ValueError(
            f"Invalid skill name '{name}'. "
            "Must be kebab-case (lowercase letters, numbers, hyphens only), max 64 chars."
        )
    
    # Validate description length
    if len(description) > 1024:
        raise ValueError(f"Description too long ({len(description)} chars). Max 1024 chars.")
    
    # Determine skill path
    skills_dir = AGENT_ROOT / "skills" / category
    skill_path = skills_dir / name
    
    if skill_path.exists():
        raise FileExistsError(f"Skill already exists at: {skill_path}")
    
    # Create directories
    skill_path.mkdir(parents=True) # Create the main skill directory first
    
    scripts_dir = skill_path / "scripts"
    references_dir = skill_path / "references"
    assets_dir = skill_path / "assets"
    input_dir = skill_path / "input"
    output_dir = skill_path / "output"
    
    scripts_dir.mkdir(parents=True, exist_ok=True)
    references_dir.mkdir(parents=True, exist_ok=True)
    assets_dir.mkdir(parents=True, exist_ok=True)
    input_dir.mkdir(parents=True, exist_ok=True)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Add .gitkeep to empty directories
    (input_dir / ".gitkeep").touch()
    (output_dir / ".gitkeep").touch()

    print(f"Created skill directory: {skill_path}")
    print(f"Created subdirectories: scripts/, references/, assets/, input/, output/")
    
    # Create SKILL.md
    skill_md_content = create_skill_md(name, description)
    (skill_path / "SKILL.md").write_text(skill_md_content)
    
    # Create template script
    script_name = name.replace("-", "_") + ".py"
    script_content = create_template_script(name)
    (scripts_dir / script_name).write_text(script_content)
    
    # Make script executable
    (scripts_dir / script_name).chmod(0o755)
    
    return skill_path


def main():
    parser = argparse.ArgumentParser(
        description="Scaffold a new Agent Skill with standardized structure."
    )
    parser.add_argument(
        "--name", "-n",
        type=str,
        required=True,
        help="Skill name in kebab-case (e.g., 'invoice-creator')"
    )
    parser.add_argument(
        "--description", "-d",
        type=str,
        required=True,
        help="Brief description of what the skill does and when to use it"
    )
    parser.add_argument(
        "--category", "-c",
        type=str,
        default="custom",
        help="Category folder (default: 'custom', e.g., 'custom/Subfolder')"
    )
    
    args = parser.parse_args()
    
    try:
        skill_path = scaffold_skill(args.name, args.description, args.category)
        print(f"✅ Skill created successfully at: {skill_path}")
        print(f"\nCreated structure:")
        print(f"  📄 SKILL.md")
        print(f"  📁 scripts/  → Your execution scripts")
        print(f"  📁 input/    → Input data and context")
        print(f"  📁 output/   → Generated results")
        print(f"  📁 assets/   → Static resources")
        print(f"  🐍 scripts/{args.name.replace('-', '_')}.py")
        print(f"\nNext steps:")
        print(f"  1. Edit SKILL.md to add detailed instructions")
        print(f"  2. Customize the template script in scripts/")
        print(f"  3. Add input files to input/ or pass via --input")
    except (ValueError, FileExistsError) as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
