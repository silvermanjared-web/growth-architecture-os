# How to verify each project

Each project has a specific job and a way to test it independently. The table lists the checks to run. For a current result, inspect the test output for the revision you plan to use.

| Member | Role | Independence | Validation | Federation contract |
|---|---|---|---|---|
| Growth Architecture OS | Canonical architecture | Yes | Repository and AI Operating System Reference checks | Yes |
| Marketing Intelligence Agent | Intelligence | Yes | Smoke, unit, security, and continuous integration checks | Yes |
| Marketing Ops Toolkit | Execution | Yes | Smoke, unit, security, and continuous integration checks | Yes |
| Marketing Ops Playbooks | Method | Yes | Repository and continuous integration checks | Yes |
| Brand Context System | Design handoff | Yes | Smoke, unit, security, context, and manifest checks | Yes |
| Private-to-Public Release Gate | Publication boundary | Yes | Go tests, security checks, and CodeQL | Yes |

## What counts as a working project?

Run the primary workflow on its own. Check that the [member contract](public-federation.md#member-contract) describes a distinct job and the limits of its authority. Inspect the result, confirm that the checks pass, and verify the project still works when optional connections are unavailable.

## When to make a change

| Candidate | Classification | Current decision |
|---|---|---|
| A new runtime dependency | Architecture | Defer until a real use case requires it |
| More repositories | Portfolio | Add only for a distinct job |
| Shared protocol adapters | Interoperability | Add only where actual execution benefits |
| More fictional examples | Proof | Add when they show a different decision |
| Visual polish | Evaluation | Maintain when it improves comprehension |
| Automated status generation | Maintenance | Useful if manual status becomes stale or costly |

## When to stop

Fix repeatable errors, rerun the relevant check, and keep the evidence with the result. Stop when the team can verify the work and use it independently.
