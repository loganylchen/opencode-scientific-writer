#!/usr/bin/env python3
"""Convert Claude skills to OpenCode agent format."""

import os
import re
import yaml
from pathlib import Path

SKILLS_DIR = Path("/home/logan/OPENCLAWD_WORKSPACE/repos/opencode-scientific-writer/skills")
OUTPUT_DIR = Path("/home/logan/OPENCLAWD_WORKSPACE/repos/opencode-scientific-writer/.opencode/agents")

# Tool mapping from Claude to OpenCode
TOOL_MAP = {
    'Read': 'read',
    'Write': 'write', 
    'Edit': 'edit',
    'Bash': 'bash',
    'WebSearch': 'web_search',
    'WebFetch': 'web_fetch',
}

def parse_frontmatter(content):
    """Extract YAML frontmatter from markdown content."""
    pattern = r'^---\s*\n(.*?)\n---\s*\n(.*)$'
    match = re.match(pattern, content, re.DOTALL)
    if match:
        try:
            frontmatter = yaml.safe_load(match.group(1))
            body = match.group(2)
            return frontmatter, body
        except yaml.YAMLError:
            return None, content
    return None, content

def convert_frontmatter(frontmatter):
    """Convert Claude frontmatter to OpenCode format."""
    if not frontmatter:
        return {}
    
    opencode_fm = {}
    
    # Copy description
    if 'description' in frontmatter:
        opencode_fm['description'] = frontmatter['description']
    
    # Set mode to subagent
    opencode_fm['mode'] = 'subagent'
    
    # Convert allowed-tools to tools format
    if 'allowed-tools' in frontmatter:
        tools = {}
        for tool in frontmatter['allowed-tools']:
            tool_key = TOOL_MAP.get(tool, tool.lower())
            tools[tool_key] = True
        opencode_fm['tools'] = tools
    else:
        # Default tools
        opencode_fm['tools'] = {
            'read': True,
            'write': True,
            'edit': True,
            'bash': True
        }
    
    return opencode_fm

def convert_content(body, skill_name):
    """Convert skill references to agent references in content."""
    # Replace skill references with agent references
    replacements = [
        (r'\bskill\b', 'agent'),
        (r'\bSkill\b', 'Agent'),
        (r'\bSKILL\b', 'AGENT'),
        (r'\bskills\b', 'agents'),
        (r'\bSkills\b', 'Agents'),
        (r'\bSKILLS\b', 'AGENTS'),
    ]
    
    for pattern, replacement in replacements:
        body = re.sub(pattern, replacement, body)
    
    return body

def convert_skill(skill_path):
    """Convert a single skill file."""
    skill_file = skill_path / "SKILL.md"
    if not skill_file.exists():
        return None
    
    content = skill_file.read_text()
    frontmatter, body = parse_frontmatter(content)
    
    # Convert frontmatter
    opencode_fm = convert_frontmatter(frontmatter)
    
    # Convert content
    skill_name = skill_path.name
    body = convert_content(body, skill_name)
    
    # Build output
    output_lines = ['---']
    output_lines.append(yaml.dump(opencode_fm, default_flow_style=False))
    output_lines.append('---')
    output_lines.append('')
    output_lines.append(body)
    
    return '\n'.join(output_lines)

def main():
    """Convert all skills."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    
    converted = []
    failed = []
    
    for skill_dir in sorted(SKILLS_DIR.iterdir()):
        if not skill_dir.is_dir():
            continue
        
        skill_name = skill_dir.name
        output_file = OUTPUT_DIR / f"{skill_name}.md"
        
        try:
            result = convert_skill(skill_dir)
            if result:
                output_file.write_text(result)
                converted.append(skill_name)
                print(f"✓ Converted: {skill_name}")
            else:
                failed.append(skill_name)
                print(f"✗ Missing SKILL.md: {skill_name}")
        except Exception as e:
            failed.append(skill_name)
            print(f"✗ Failed {skill_name}: {e}")
    
    print(f"\n=== Conversion Complete ===")
    print(f"Converted: {len(converted)} skills")
    print(f"Failed: {len(failed)} skills")
    
    if failed:
        print(f"\nFailed skills: {', '.join(failed)}")

if __name__ == "__main__":
    main()
