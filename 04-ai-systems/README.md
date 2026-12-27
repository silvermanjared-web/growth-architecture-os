# How I use AI to scale campaign checks

A report flags a change in one market. Can we check the other markets the same way? Before I ask a tool to repeat the work, I want to see the source it used and what it can change.

## Start with one operation

The [AI Operating System Reference](ai-operating-system-reference/README.md) shows how a client can discover a capability, check its authority, run it, and inspect the receipt. Its smoke, unit, and security tests cover the reference runtime.

Use the same rules when a second client connects through the Model Context Protocol (MCP). Identify the source, separate observation from a proposed change, and limit any write to its approved target. Routine work can proceed within the permission already granted. Keep consequential decisions with the person responsible for them.

## Guides

- [AI operating model](ai-operating-model.md) covers adoption in growth and marketing operations.
- [Agent workflows](agent-workflows.md) include briefs, results, conversion tests, case studies, and quality checks.
- [Prompt library](prompt-library.md) connects executive communications to their sources.
- [Governance and risk](governance-and-risk.md) address confidentiality, accuracy, ownership, tone, and risk.

## Public implementation examples

| Repository | What to inspect |
|---|---|
| [Marketing Intelligence Agent](https://github.com/silvermanjared-web/marketing-intelligence-agent) | Briefs with sources, capability discovery, agent routing, and receipts |
| [Marketing Ops Toolkit](https://github.com/silvermanjared-web/marketing-ops-toolkit) | Deterministic checks and five bounded mutation contracts |
| [Brand Context System](https://github.com/silvermanjared-web/brand-context-system) | Source context, design extraction, approved tokens, and implementation handoff |
| [Private-to-Public Release Gate](https://github.com/silvermanjared-web/private-to-public-release-gate) | Privacy scans, evidence of changes, and checks that block publication when required evidence is missing |

## Before repeating the work

Run one check from start to finish. Confirm what happened, record the evidence, and automate predictable cleanup within the approved scope. Could a colleague use that receipt to decide whether to act?
