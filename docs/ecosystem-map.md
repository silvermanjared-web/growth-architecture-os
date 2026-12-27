# How the GitHub projects work together

A publisher wants another quarter. The report shows twice as many inquiries as the other placement. Great. How many did sales accept?

In this [fictional campaign](../scenarios/publisher-renewal.md), display brought in 120 inquiries and the newsletter brought in 60. Sales accepted four opportunities from display and eight from the newsletter. I’d buy one more newsletter placement and check the sales records before committing to a quarter.

Here’s where I’d turn if a colleague wanted to check my recommendation.

## Where to start

| Question | Repository | What to look for |
| --- | --- | --- |
| Who made the call? | [`silvermanjared-web`](https://github.com/silvermanjared-web) | My role, the teams I worked with, and links to the cases |
| What would change the decision? | [`growth-architecture-os`](../README.md) | Investment decisions, operating models, diagnostics, playbooks, and the shared technical reference |
| Can we trust the count? | [`marketing-ops-playbooks`](https://github.com/silvermanjared-web/marketing-ops-playbooks) | Checks for campaign naming, funnel data, quality, ownership, and performance |
| What changed since the last review? | [`marketing-intelligence-agent`](https://github.com/silvermanjared-web/marketing-intelligence-agent) | Briefs tied to sources, capability discovery, task routing, and records of each run |
| What can the tool change? | [`marketing-ops-toolkit`](https://github.com/silvermanjared-web/marketing-ops-toolkit) | Repeatable checks, platform utilities, and five contracts that limit what each write can change |
| How does approved artwork become a component? | [`brand-context-system`](https://github.com/silvermanjared-web/brand-context-system) | Source records, reviewed design extraction, design tokens, style sheets, and component contracts |
| What did the earlier version look like? | `brand-design-system-starter` | The earlier standalone design system, kept for historical reference |
| What can we publish? | [`private-to-public-release-gate`](https://github.com/silvermanjared-web/private-to-public-release-gate) | Explicit export decisions, privacy scans, approved overlays, and Git comparisons that flag unexpected changes |

[Choose a question by role](evaluator-paths.md) · [Compare the tools](capability-catalog.md)

## How a team checks the work

I use AI to help run the same campaign checks across markets. If a check flags a change, the next person needs to see which source it used, what it found, and whether it changed anything.

The [AI Operating System Reference](../04-ai-systems/ai-operating-system-reference/README.md) documents and tests that sequence. The diagram shows how each project can inform a decision. Each runs independently.

```mermaid
flowchart LR
    G[Growth Architecture OS] --> M[Marketing Ops Playbooks]
    G --> I[Marketing Intelligence Agent]
    G --> O[Marketing Ops Toolkit]
    G --> C[Brand Context System]
    G --> P[Private-to-Public Release Gate]
    M --> D[Decisions]
    I --> D
    O --> D
    C --> D
    P --> D
```

1. Check the source, the reporting period, and the definition of the result.
2. Look up the operations the tool supports and whether each can read or write.
3. Send the task to the tool that owns that operation.
4. Before a write, [check the target, permitted inputs, and required approval](../04-ai-systems/ai-operating-system-reference/docs/bounded-execution.md).
5. Keep the execution receipt so another person or software client can check what ran.
6. Return the evidence to the person who can approve the next investment.

## Who owns each project?

Growth Architecture OS maintains the [shared terms](common-language.md) and [relationships between projects](public-federation.md). Each project owns its implementation, tests, and maintenance. For work drawn from a private source, the release gate checks the proposed public files against the export decision.
