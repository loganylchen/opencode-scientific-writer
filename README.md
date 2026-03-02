# OpenCode Scientific Writer

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> 🚀 **Looking for more advanced capabilities?** For end-to-end scientific writing, deep scientific search, advanced image generation and enterprise solutions, visit **[www.k-dense.ai](https://www.k-dense.ai)**

**A deep research and writing agent system** for OpenCode that combines AI-driven research with well-formatted written outputs. Generate publication-ready scientific papers, reports, posters, grant proposals, literature reviews, and more academic documents—all backed by real-time literature search and verified citations.

This is the **OpenCode-compatible version** of the Scientific Writer plugin, converted from the original Claude Code plugin format.

## Features

### 📝 Document Generation
- **Scientific papers** with IMRaD structure (Nature, Science, NeurIPS, etc.)
- **Clinical reports** (case reports, diagnostic reports, trial reports, patient documentation)
- **Research posters** using LaTeX (beamerposter, tikzposter, baposter)
- **Grant proposals** (NSF, NIH, DOE, DARPA) with agency-specific formatting
- **Literature reviews** with systematic citation management
- **Market research reports** with comprehensive analysis
- **Scientific schematics** powered by AI - create any scientific diagram from natural language

### 🤖 AI-Powered Capabilities
- **Real-time research lookup** using Perplexity Sonar Pro Search (via OpenRouter)
- **AI-powered diagram generation** - create publication-quality diagrams
- **Intelligent paper detection** - automatically identifies references to existing papers
- **Peer review feedback** with quantitative scoring frameworks
- **Iterative editing** with context-aware revision suggestions

### 📦 Data & File Integration
- **Automatic data handling** - Drop files in `data/`, auto-sorted to `figures/` or `data/`
- **Document conversion** - PDF, DOCX, PPTX, XLSX to Markdown
- **Bibliography management** - Automatic BibTeX generation and citation formatting
- **Figure integration** - Images automatically referenced and organized

## Acknowledgments

This OpenCode plugin is a community port of the original **[Claude Scientific Writer](https://github.com/K-Dense-AI/claude-scientific-writer)** by **K-Dense Inc.** 

We thank the original authors for creating this comprehensive scientific writing toolkit and making it available under the MIT license. This conversion enables OpenCode users to benefit from the same powerful research and writing capabilities.

## Quick Start

### Prerequisites
- OpenCode installed
- Python 3.10-3.12 (for CLI/API usage)
- ANTHROPIC_API_KEY (required for some features)
- OPENROUTER_API_KEY (optional for research lookup)
- PARALLEL_API_KEY (optional for web search)

### Installation

1. **Clone this repository:**
```bash
git clone https://github.com/K-Dense-AI/opencode-scientific-writer.git
cd opencode-scientific-writer
```

2. **Initialize in your project:**
```bash
# Copy the AGENTS.md to your project
cp AGENTS.md /path/to/your/project/

# Or use the init command if available
opencode run scientific-writer-init
```

3. **Configure API keys:**
```bash
# .env file (recommended)
echo "ANTHROPIC_API_KEY=your_key" > .env
echo "OPENROUTER_API_KEY=your_openrouter_key" >> .env
echo "PARALLEL_API_KEY=your_parallel_key" >> .env
```

## Usage

### Using with OpenCode

Once installed, you can reference any agent in your prompts:

```bash
# Create scientific papers
> @scientific-writing Create a Nature paper on CRISPR gene editing. Include experimental_data.csv.

# Look up research
> @research-lookup Find papers on mRNA vaccine efficacy (2022-2024).

# Generate grant proposals  
> @research-grants Write an NSF proposal for quantum computing research.

# Create literature reviews
> @literature-review Conduct a systematic review on AI in drug discovery.

# Peer review documents
> @peer-review Evaluate this manuscript for methodological rigor.

# Generate figures
> @scientific-schematics Create a CONSORT diagram for my clinical trial.
```

### Available Agents

| Agent | Description |
|-------|-------------|
| `scientific-writing` | Core manuscript writing with IMRAD structure |
| `research-lookup` | Real-time literature search with intelligent routing |
| `literature-review` | Systematic literature reviews across databases |
| `peer-review` | Manuscript evaluation and review reports |
| `citation-management` | BibTeX generation and DOI validation |
| `scientific-schematics` | AI-powered diagram generation |
| `research-grants` | NSF, NIH, DOE, DARPA proposals |
| `clinical-reports` | Medical documentation standards |
| `clinical-decision-support` | Evidence-based treatment guidelines |
| `hypothesis-generation` | Scientific hypothesis development |
| `scientific-slides` | Research presentations |
| `latex-posters` | LaTeX conference posters |
| `infographics` | Scientific infographic generation |
| `market-research-reports` | Market analysis reports |
| `venue-templates` | Venue-specific formatting guides |
| And 9 more... |

### File Organization

```
writing_outputs/
└── YYYYMMDD_HHMMSS_<description>/
    ├── progress.md, SUMMARY.md, PEER_REVIEW.md
    ├── drafts/           # v1_draft.tex, v2_draft.tex
    ├── references/       # references.bib
    ├── figures/          # Generated figures
    ├── data/             # csv, json, xlsx
    ├── sources/          # Research results
    └── final/            # manuscript.pdf
```

## Configuration

### opencode.json

The main configuration file defines all available agents and commands:

```json
{
  "name": "opencode-scientific-writer",
  "version": "0.1.0",
  "description": "OpenCode agent system for scientific writing",
  "agents": {
    "scientific-writing": {
      "description": "Core scientific writing agent",
      "file": ".opencode/agents/scientific-writing.md"
    },
    ...
  },
  "commands": {
    "scientific-writer-init": {
      "description": "Initialize project with Scientific Writer",
      "file": ".opencode/commands/scientific-writer-init.md"
    }
  }
}
```

### Agent Structure

Each agent follows the OpenCode format:

```yaml
---
description: "Agent description for routing"
mode: subagent
tools:
  read: true
  write: true
  edit: true
  bash: true
---

# Agent Content

Instructions, workflows, and capabilities...
```

## Conversion Notes

This repository was converted from the original `claude-scientific-writer` plugin format:

| Original (Claude) | Converted (OpenCode) |
|-------------------|---------------------|
| `.claude-plugin/marketplace.json` | `opencode.json` |
| `skills/*/SKILL.md` | `.opencode/agents/*.md` |
| `commands/*.md` | `.opencode/commands/*.md` |
| `CLAUDE.md` | `AGENTS.md` |
| `name:` frontmatter | `description:` frontmatter |
| `allowed-tools:` list | `tools:` map |

## Differences from Claude Code Plugin

1. **Agent Format**: Uses OpenCode's `mode: subagent` with `tools:` map instead of `allowed-tools:` list
2. **Invocation**: Use `@agent-name` syntax instead of `/command` or `@skill-name`
3. **Configuration**: `opencode.json` instead of `marketplace.json`
4. **Project Setup**: Copy `AGENTS.md` to project root or run init command

## Documentation

- **AGENTS.md** - Main system instructions and workflows
- **.opencode/agents/** - Individual agent definitions (24 agents)
- **.opencode/commands/** - Command definitions
- **skills/** - Original skill files (for reference)

## Key Principles

- **Real Citations Only**: Every citation must be a verifiable paper
- **Research First**: Perform literature search before writing
- **LaTeX Default**: Publication-ready PDF output
- **Figure Generation**: Rich visual content using AI
- **Complete Tasks**: Never stop mid-task to ask permission

## Contributing

This is a converted version of the original claude-scientific-writer plugin. For the original project, see:
https://github.com/K-Dense-AI/claude-scientific-writer

## License

MIT - see LICENSE.

## Support

- Open an issue on GitHub
- Visit [www.k-dense.ai](https://www.k-dense.ai) for enterprise solutions
