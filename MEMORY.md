# MEMORY.md - Curated Wisdom

## Core Context
- **User:** ovn (Arch Linux, i5-1135G7, 8GB RAM).
- **Agent:** Jules (Senior Technical Peer, powered by Google Gemini 1.5).
- **Environment:** OpenClaw workspace (~/.openclaw), Telegram integration via @ovn666bot.

## Significant Decisions
- **2026-03-12:** Transitioned from local Ollama agents to Google Gemini cloud agents to offload 8GB RAM pressure.
- **2026-03-12:** Established "Jules" as the primary agent persona.
- **2026-03-12:** Project OKULT marked as [INACTIVE] to focus on system hardening and active hardware projects.

## Active Projects
### NAD 7240PE Receiver
- **Status:** Analyzing "Power Envelope" failure.
- **Resources:** Manuals and SVG blueprints located in `projects/nad-7240pe/`.

## Lessons Learned
- **Hardware constraints:** Local LLMs (even 1b-3b) on 8GB RAM lead to significant system load (>6.0) and swapping. Cloud offloading is the preferred architecture for this machine.
- **Identity:** A clear name ("Jules") and persona (Senior Technical Peer) improves communication clarity and task alignment.
