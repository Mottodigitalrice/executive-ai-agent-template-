# File Placement Rule

When creating or updating any file, classify its content and place it in the correct layer:

## Business Philosophy (`business-philosophy/`)
- Beliefs, values, principles, identity, voice, mission, vision
- "We believe...", "We value...", "Our approach is..."
- WHY we do things
- Owner-controlled, read-only for agents

## Business Operations (`business-operations/`)
- Procedures, playbooks, checklists, pricing, stack, scheduling preferences
- "How to...", "Steps to...", "When X do Y...", numbers, dates, tiers, references
- HOW the business runs day-to-day
- Organized by department: finance/, marketing/, sales/, product/, technology/, operations/

## Agent Operations (`agent-operations/`)
- AI system behavior rules: delegation, handoff, file management, config tracking
- "The agent must...", "Always/never do X when..."
- HOW the AI system works — same for every client
- These rules govern agent behavior, not business decisions

## Rules
- Never mix layers in a single file. If content spans two layers, split it.
- When in doubt: if it has numbers/dates/steps → business-operations. If it has beliefs/values → business-philosophy. If it governs agent behavior → agent-operations.
- Duplicating information across layers is prohibited. Store each fact once, reference it from other locations.
- When removing duplicated content, replace with a reference: "See `{path}` for {topic}"
