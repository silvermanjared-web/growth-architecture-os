# AI Operating System Reference

The tool says it saved a report. Which file did it write?

This small public example shows how a client discovers an operation, checks its authority, and verifies the result. It uses a local sandbox. Private integrations, credentials, and personal data stay outside the example.

## Run the checks

From the repository root, run the smoke, unit, and security tests.

```bash
cd 04-ai-systems/ai-operating-system-reference
npm test
```

## What to inspect

| File | What to look for |
| --- | --- |
| [Reference runtime](tools/reference_runtime.py) | The operations that `discover()` returns and how `execute()` handles each request |
| [Capability contract](templates/capability-contract.json) | The target, inputs, confirmation requirement, and return values for `artifact.write` |
| [Receipt schema](templates/receipt.schema.json) | The fields a client can check after a run |
| [Bounded execution](docs/bounded-execution.md) | How a write stays within its approved target |
| [Interoperability](references/interoperability.md) | How ChatGPT, Claude, command-line tools, or clients using the Model Context Protocol (MCP) can use the same contract |

## What can the runtime change?

The registry declares two capabilities. The runtime creates the sandbox root if it is missing.

| Request | Effect | Evidence |
| --- | --- | --- |
| `system.inspect` | `read` | An `observed` receipt lists the root and its entries. |
| `artifact.write` | `write` | After confirmation, an `executed` receipt gives the relative path and byte count. |

An unknown operation or a missing confirmation returns a `refused` receipt with a reason. A target outside the sandbox raises `ValueError` before the file write.

## How the work moves through the system

The diagram describes the wider design. A client can preview a proposal before asking the runtime to act. The runtime itself declares only `read` and `write` effects.

```mermaid
flowchart LR
    U[User or operator] --> I[Intent + context]
    I --> D[Capability discovery]
    D --> R[Router]
    R --> A{Authority boundary}
    A -->|observe| O[Read / inspect]
    A -->|propose| P[Plan / preview]
    A -->|mutate| M[Bounded execution]
    O --> E[Receipt + evidence]
    P --> E
    M --> E
    E --> S[State / health / next action]
    S --> U
```

## Observe → Propose → Mutate

1. **Observe.** Identify the authoritative source and inspect the current state.
2. **Propose.** Show the target, the inputs, and the expected change.
3. **Mutate.** Route the work to the permitted operation and check its authority before it writes.

### Capability contract

Name the operation, the inputs it accepts, the targets it can touch, and the approval it requires. Show what the caller receives after success or refusal.

### Receipt contract

A receipt includes `run_id`, `capability`, `effect`, `status`, and `evidence`. The optional `reason` explains a refusal. For a file write, use the returned path to check the saved contents against the request. The byte count alone cannot tell you what the report says.

### Bounded convergence

Check the result, run any approved routine cleanup, and record remaining issues. A separate change needs its own scope and authority.

## Where the pattern appears

- `marketing-intelligence-agent` connects findings to sources and routes tasks to agents.
- `marketing-ops-toolkit` runs repeatable checks and limits the changes each operation can make.
- [Brand Context System](https://github.com/silvermanjared-web/brand-context-system) (`brand-context-system`) packages approved sources and design tokens for implementation.
- `private-to-public-release-gate` checks which files a team can publish from private work.
- `growth-architecture-os` connects the technical evidence to marketing decisions.

## How to read this package

If you are evaluating leadership judgment, read this README and `docs/bounded-execution.md`.

If you are evaluating technical depth, inspect `tools/reference_runtime.py`, the templates, and tests.

If you are evaluating client interoperability, read `references/interoperability.md`, `CHATGPT.md`, and `CLAUDE.md`.

If you are evaluating safety and ownership, read `GOVERNANCE.md`, `SECURITY.md`, and `USAGE.md`.

## Further reading

- [AI operating model](../ai-operating-model.md)
- [Agent workflows](../agent-workflows.md)
- [Governance and risk](../governance-and-risk.md)
- [Project map](../../docs/ecosystem-map.md)

## IP and usage

This package is public for professional review and architectural reference. It is not a distribution of the private systems from which the patterns were learned and is not licensed for commercial reuse, resale, model training, or derivative productization without permission.

See [USAGE.md](USAGE.md).
