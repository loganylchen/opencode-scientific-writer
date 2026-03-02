---
description: Initialize the current project with Scientific Writer - a deep research and writing tool that combines AI-driven research with well-formatted written outputs.
---

# Scientific Writer Project Setup

When the user runs the `scientific-writer-init` command, do the following:

## Step 1: Check for Existing AGENTS.md

1. Check if an `AGENTS.md` file exists in the current working directory.
   
2. If it exists:
   - Ask the user whether to:
     - a) **Back up** the existing file as `AGENTS.md.bak` and replace it with the Scientific Writer configuration, or
     - b) **Merge** the Scientific Writer settings into the existing file (append to end), or
     - c) **Cancel** the operation.
   
3. Wait for user response before proceeding.

## Step 2: Locate the Template File Path

Find the path to the Scientific Writer template file. Try these locations:

1. `templates/CLAUDE.scientific-writer.md` (in the plugin directory)
2. `.opencode/templates/CLAUDE.scientific-writer.md`
3. Look for any file matching `*scientific-writer*.md` in templates directories

## Step 3: Create or Update AGENTS.md

**All options below must use terminal commands only.**

### Option A: Replace (with backup)
Use terminal commands to:
1. Rename existing `AGENTS.md` to `AGENTS.md.bak`:
   ```bash
   mv AGENTS.md AGENTS.md.bak
   ```
2. Copy the template file to `AGENTS.md`:
   ```bash
   cp {template_path} AGENTS.md
   ```
3. Print: "✅ Backed up existing AGENTS.md to AGENTS.md.bak and created new Scientific Writer configuration"

### Option B: Merge
Use terminal commands to:
1. Append a separator to existing `AGENTS.md`:
   ```bash
   echo -e "\n\n---\n\n# Scientific Writer Configuration (Added by Plugin)\n" >> AGENTS.md
   ```
2. Append the template file contents:
   ```bash
   cat {template_path} >> AGENTS.md
   ```
3. Print: "✅ Merged Scientific Writer configuration into existing AGENTS.md"

### Option C: Create New (Default)
If no existing file, use terminal command to:
1. Copy the template file to `AGENTS.md`:
   ```bash
   cp {template_path} AGENTS.md
   ```
2. Print: "✅ Created AGENTS.md with Scientific Writer configuration"

## Step 4: Create .opencode Directory Structure

If it doesn't exist, create the OpenCode configuration:

```bash
mkdir -p .opencode/agents .opencode/commands
```

## Step 5: Summarize What Was Installed

After writing the file, provide a brief summary:

```
🎉 Scientific Writer has been initialized in this project!

📋 What's Included:
- A deep research and writing tool that combines AI-driven research with well-formatted written outputs
- Complete scientific writing workflow with real-time literature search and verified citations
- 24+ specialized agents for academic writing:
  • scientific-writing: Core manuscript writing
  • research-lookup: Real-time literature search
  • peer-review: Systematic manuscript evaluation
  • citation-management: BibTeX and reference handling
  • literature-review: Systematic literature reviews
  • clinical-reports: Medical documentation standards
  • research-grants: NSF, NIH, DOE proposal support
  • scientific-slides: Research presentations
  • latex-posters: Conference poster generation
  • scientific-schematics: AI diagram generation
  • And 14 more specialized agents...

📝 Document Types Supported:
- Scientific papers (Nature, Science, NeurIPS, IEEE, etc.)
- Clinical reports (case reports, trial documentation)
- Grant proposals (NSF, NIH, DOE, DARPA)
- Research posters and presentations
- Literature reviews and systematic reviews
- Market research reports
- Infographics and visual summaries

🚀 Getting Started:
1. Your AGENTS.md file is now configured in the project root
2. All agents are automatically available in this project
3. Start with prompts like:
   - "Create a Nature paper on [topic]"
   - "Generate an NSF grant proposal for [research]"
   - "Review this manuscript using peer-review standards"
   - "Create conference slides on [topic]"
   - "@research-lookup Find papers on [topic]"

💡 Tips:
- The research-lookup agent automatically finds real papers and citations
- All documents default to LaTeX format (publication-ready)
- Peer review is conducted automatically after paper generation
- Use @agent-name to invoke specific agents
- You can edit the AGENTS.md file to customize behavior

📚 Documentation:
- Agent details: Browse the .opencode/agents/ directory
- Full docs: https://github.com/K-Dense-AI/opencode-scientific-writer

Happy writing! 🔬📄
```

## Step 6: Final Reminders

Remind the user:
- The `AGENTS.md` file can be opened and edited manually at any time
- All 24 agents are now available for use in this project
- They can ask "What agents are available?" to see the full list
- They can reference specific agents like "@research-lookup" in their prompts

## Error Handling

If any errors occur during file creation:
- Report the specific error to the user
- Suggest manual steps (e.g., creating the file manually)
- Provide fallback template paths
- If template still can't be found, offer to create a basic AGENTS.md with minimal scientific writing instructions
