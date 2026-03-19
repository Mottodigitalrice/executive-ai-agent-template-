# Executive AI Agent Template

An AI-powered executive operating system that coordinates your business operations through specialized AI agents. Built for Claude Code.

## What This Is

This is a ready-to-use template for running your business with AI agents. It follows the EOS (Entrepreneurial Operating System) pattern:

- **You** (the founder) set direction and make decisions
- **The Coordinator** (Claude Code) routes work to the right specialist
- **C-Suite Agents** (CPO, CTO, CMO, COO, CFO) handle strategy in their domains
- **Vendor Agents** (notion-ops, researcher, content-writer, vps-ops, n8n-builder) execute tasks

## Prerequisites

Before you start, you'll need:

- [ ] [Claude Code](https://claude.ai/claude-code) installed (VS Code extension or CLI)
- [ ] A VPS (Virtual Private Server) — any provider works (DigitalOcean, Hetzner, RackNerd, etc.)
- [ ] A [Notion](https://notion.so) account (free tier works)
- [ ] Basic familiarity with your terminal (or willingness to learn — the setup wizard will guide you)

## Quick Start

1. **Clone this template:**
   ```bash
   gh repo create my-company-ai --template executive-ai-agent-template --clone
   cd my-company-ai
   ```

2. **Open in VS Code with Claude Code, or run Claude Code CLI:**
   ```bash
   claude
   ```

3. **Run Setup Mode:**
   ```
   /setup-mode
   ```
   This walks you through everything: VPS connection, Notion setup, API deployment, n8n automation, and filling in your business philosophy and operations.

4. **Start working:**
   ```
   What's on my plate today?
   ```

## Need Help?

Run `/tutorial-mode` at any time for guided walkthroughs of any feature. Topics include:

- Understanding your system
- Daily operations
- Working with agents
- Customization
- Troubleshooting

## Structure

```
business-philosophy/    → WHO you are (values, identity, voice)
business-operations/    → HOW you run the business (SOPs, pricing, playbooks)
agent-operations/       → HOW the AI system works (rules for agents)
projects/               → Per-project documentation
DEVELOPMENT/            → Code and builds
ideas/                  → Idea capture and routing
.claude/                → Agent definitions, skills, rules
```

## License

Private template. Do not redistribute.
