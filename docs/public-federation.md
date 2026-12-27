# How the public projects work together

Can another team use the result without installing every tool that helped produce it?

Growth Architecture OS defines the shared architecture and [terminology](common-language.md). Each project owns its implementation and tests. A team can use one project on its own or pass a documented result to another.

```mermaid
flowchart TD
    G[Growth Architecture OS<br/>canonical architecture + common language]
    G --> I[Marketing Intelligence Agent<br/>intelligence]
    G --> O[Marketing Ops Toolkit<br/>execution]
    G --> P[Marketing Ops Playbooks<br/>method]
    G --> C[Brand Context System<br/>context + implementation]
    G --> R[Private-to-Public Release Gate<br/>publication boundary]

    I <--> O
    I <--> P
    P <--> O
    C <--> I
    C <--> O
    R -. publication boundary .-> I
    R -. publication boundary .-> O
    R -. publication boundary .-> P
    R -. publication boundary .-> C
```

The arrows show optional connections. Each project can run independently.

## Member contract

Each project records six details in its `FEDERATION.md` file.

| Field | Question |
| --- | --- |
| Role | Which problem does this project solve? |
| Provides | What output, method, or capability can another team use? |
| Consumes | Which inputs can it accept? |
| Authority | What can it read or change? |
| Independence | How can someone use it on its own? |
| Canonical parent | Which standards does it share with [Growth Architecture OS](../FEDERATION.md)? |

## Members

| Member | Role | Provides |
|---|---|---|
| Growth Architecture OS | Canonical architecture | shared terms, growth principles, the AI Operating System Reference, and decision rules |
| Marketing Intelligence Agent | Intelligence | briefs tied to sources, signals, routing, and receipts |
| Marketing Ops Toolkit | Execution | repeatable checks, limited writes, and receipts |
| Marketing Ops Playbooks | Method | diagnostics, the Full-Cycle Growth Loop, and reusable methods |
| Brand Context System | Context + implementation | structured sources, extraction, design tokens, and component contracts |
| Private-to-Public Release Gate | Publication boundary | privacy scans, export decisions, and evidence of changes |

## How a handoff works

### From a playbook to a check

A playbook defines how to check lead quality. Marketing Intelligence Agent can compare the evidence with that method. Marketing Ops Toolkit can run a specific check within its approved scope.

### From a design file to a brief

Brand Context System can supply reviewed design values and their sources. Marketing Intelligence Agent can use that information when preparing a brief. [See how to handle a missing font](../scenarios/context-to-execution.md).

### From a receipt to the next plan

A Toolkit receipt can tell the Intelligence Agent which check ran and what it found. The team can use the Full-Cycle Growth Loop to carry that finding into the next brief.

### From a private source to a public file

When a public file comes from private work, the release gate checks what the team approved for export. The public project runs independently after release.

## When to add a project

A new member needs a distinct job, a useful standalone workflow, and a stable output, method, or capability. Describe its authority and show which gap it fills in the existing projects.

## How to connect projects

Start with the simplest option that supports the work.

1. Link to the source and use shared terms.
2. Document the inputs and outputs both projects expect.
3. Add a machine-readable schema if software needs to check the exchange.
4. Add a small client adapter when the formats differ.
5. Use a shared protocol such as the Model Context Protocol (MCP) when the client needs to run an operation.

## Who owns changes?

Growth Architecture OS maintains the shared architecture and vocabulary. Each member can release ordinary improvements independently. When an interface changes, keep earlier files readable where practical and test the handoff with the team that uses them.
