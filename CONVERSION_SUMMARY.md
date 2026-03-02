# OpenCode Conversion Summary

## Overview

Successfully converted the `claude-scientific-writer` plugin to OpenCode format.

## What Was Converted

### 1. Configuration File
- **Created**: `opencode.json`
- Contains: 24 agents and 1 command
- Format: OpenCode plugin configuration

### 2. Agents Directory (`.opencode/agents/`)
Converted 24 skills from Claude SKILL.md format to OpenCode agent format:

| Agent | Original Skill | Status |
|-------|---------------|--------|
| scientific-writing | scientific-writing | ✓ |
| research-lookup | research-lookup | ✓ |
| peer-review | peer-review | ✓ |
| literature-review | literature-review | ✓ |
| citation-management | citation-management | ✓ |
| scientific-schematics | scientific-schematics | ✓ |
| research-grants | research-grants | ✓ |
| clinical-reports | clinical-reports | ✓ |
| clinical-decision-support | clinical-decision-support | ✓ |
| hypothesis-generation | hypothesis-generation | ✓ |
| scientific-slides | scientific-slides | ✓ |
| latex-posters | latex-posters | ✓ |
| pptx-posters | pptx-posters | ✓ |
| infographics | infographics | ✓ |
| market-research-reports | market-research-reports | ✓ |
| treatment-plans | treatment-plans | ✓ |
| venue-templates | venue-templates | ✓ |
| scientific-critical-thinking | scientific-critical-thinking | ✓ |
| scholar-evaluation | scholar-evaluation | ✓ |
| parallel-web | parallel-web | ✓ |
| paper-2-web | paper-2-web | ✓ |
| markitdown | markitdown | ✓ |
| document-skills | Combined DOCX/PDF/PPTX/XLSX | ✓ |
| generate-image | generate-image | ✓ |

### 3. Commands Directory (`.opencode/commands/`)
- **Converted**: `scientific-writer-init.md`
- Updated references from CLAUDE.md to AGENTS.md
- Updated for OpenCode command structure

### 4. Project Instructions
- **Created**: `AGENTS.md` (from CLAUDE.md template)
- Updated header and added agent listing section
- Changed "skill" references to "agent" throughout

### 5. Documentation
- **Updated**: `README.md` with OpenCode-specific instructions
- Installation via OpenCode
- Agent invocation syntax (`@agent-name`)
- Configuration structure

### 6. Conversion Script
- **Created**: `convert_skills.py`
- Reusable script for converting frontmatter format
- Maps Claude `allowed-tools` to OpenCode `tools` format
- Converts "skill" references to "agent"

## Format Changes

### Frontmatter Conversion

**Claude format:**
```yaml
---
name: skill-name
description: "..."
allowed-tools: [Read, Write, Edit, Bash]
---
```

**OpenCode format:**
```yaml
---
description: "..."
mode: subagent
tools:
  read: true
  write: true
  edit: true
  bash: true
---
```

### Content Updates
- Replaced "skill" with "agent" throughout
- Replaced "Skill" with "Agent"
- Replaced "SKILL" with "AGENT"
- Updated references to other skills/agents

## Next Steps

1. **Create a new GitHub repository** (e.g., `opencode-scientific-writer`)
2. **Update the remote**:
   ```bash
   git remote set-url origin https://github.com/YOUR_USERNAME/opencode-scientific-writer.git
   ```
3. **Push the converted code**:
   ```bash
   git push -u origin main
   ```

## File Structure

```
opencode-scientific-writer/
├── .opencode/
│   ├── agents/           # 24 agent markdown files
│   └── commands/         # 1 command markdown file
├── opencode.json         # Plugin configuration
├── AGENTS.md            # Project instructions
├── README.md            # Updated documentation
├── convert_skills.py    # Conversion script
└── skills/              # Original skills (reference)
```

## Testing

To test the conversion:
1. Copy `AGENTS.md` to a project directory
2. Reference agents using `@agent-name` syntax
3. Verify agents load correctly in OpenCode

## Commit Information

- **Commit**: 4697593
- **Message**: "Convert claude-scientific-writer to OpenCode format"
- **Files changed**: 29
- **Insertions**: 17,693
- **Deletions**: 495

All changes are staged and committed locally, ready to push to a new repository.
