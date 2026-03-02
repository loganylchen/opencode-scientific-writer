// OpenCode Scientific Writer Plugin
// Registers 24 scientific writing agents as custom tools

import { readFileSync } from "fs"
import { join, dirname } from "path"
import { fileURLToPath } from "url"

const __dirname = dirname(fileURLToPath(import.meta.url))

const agents = {
  "scientific-writing": "Core scientific writing agent for manuscripts and papers",
  "research-lookup": "Real-time research information lookup",
  "peer-review": "Systematic peer review toolkit", 
  "literature-review": "Comprehensive systematic literature reviews",
  "citation-management": "Citation search and BibTeX generation",
  "scientific-schematics": "AI-powered diagram generation",
  "research-grants": "Grant proposal writing",
  "clinical-reports": "Clinical documentation",
  "clinical-decision-support": "Evidence-based clinical decision support",
  "hypothesis-generation": "Scientific hypothesis development",
  "scientific-slides": "Research presentations",
  "latex-posters": "LaTeX conference posters",
  "pptx-posters": "PowerPoint posters",
  "infographics": "Scientific infographics",
  "market-research-reports": "Market analysis reports",
  "treatment-plans": "Patient treatment planning",
  "venue-templates": "Venue-specific formatting",
  "scientific-critical-thinking": "Critical evaluation frameworks",
  "scholar-evaluation": "Research quality assessment",
  "parallel-web": "Parallel web search",
  "paper-2-web": "Convert papers to web content",
  "markitdown": "Document conversion",
  "document-skills": "Document manipulation",
  "generate-image": "AI image generation"
}

export default async function ScientificWriterPlugin({ client }) {
  // Log plugin initialization
  await client.app.log({
    body: {
      service: "opencode-scientific-writer",
      level: "info",
      message: `Initializing ${Object.keys(agents).length} scientific writing agents`
    }
  })

  // Create tools for each agent
  const tools = {}
  
  for (const [name, description] of Object.entries(agents)) {
    tools[name] = {
      description,
      args: {
        type: "object",
        properties: {
          prompt: {
            type: "string",
            description: "The task or question for the agent"
          },
          context: {
            type: "string",
            description: "Additional context for the task"
          }
        },
        required: ["prompt"]
      },
      execute: async (args, ctx) => {
        const agentPath = join(__dirname, "agents", `${name}.md`)
        
        try {
          const instructions = readFileSync(agentPath, "utf-8")
          
          return {
            content: [
              {
                type: "text",
                text: `## Agent: ${name}\n\n${instructions}\n\n---\n\n**Task:** ${args.prompt}\n\n${args.context ? `**Context:** ${args.context}` : ""}`
              }
            ]
          }
        } catch (error) {
          return {
            content: [
              {
                type: "text", 
                text: `Error: Agent ${name} not found at ${agentPath}`
              }
            ],
            isError: true
          }
        }
      }
    }
  }

  return {
    tool: tools
  }
}
