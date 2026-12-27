# What I build and what the tools can do

## How I check a campaign

A buyer asked for a call. Did a sales rep get the request?

I start with the offer, follow the form submission into HubSpot, and check the task in Salesforce. [Trace a sample campaign](../02-growth-architecture/b2b-demand-generation.md) or [see what I configured directly](growth-capabilities.md).

| Area | What I work on |
| --- | --- |
| Investment | Forecast demand, size the audience, research publishers, negotiate terms, and plan and buy media |
| Creative and conversion | Develop banners, audio, video, landing pages, blogs, podcasts, and newsletters, then test the offer and conversion path |
| Marketing operations | Configure HubSpot and its Salesforce integration, check lead routing, segment audiences, build email series, and test delivery |
| Measurement | Set up consent management, tagging, server-to-server measurement, and attribution. Check reporting against the requests sales qualified |
| Organic discovery | Manage search engine optimization (SEO), answer engine optimization (AEO), organic social, business profiles, and review sites |
| Media mix | Compare geographic markets for paid search, paid social, display, print, outdoor, linear and streaming TV, and audio |
| Delivery | Manage products and projects, define team roles, and use AI to scale campaign checks and reporting |

[See how the numbers change a renewal decision](../scenarios/publisher-renewal.md)

## Growth architecture

| Decision | Who owns the method? | What to examine |
| --- | --- | --- |
| Where did we lose the buyer? | Growth Architecture OS | [Lead quality audit](../03-playbooks/lead-quality-audit.md), operating models, and case studies |
| What can we afford to pay? | Growth Architecture OS | [Media costs and financial outcomes](../06-reference/media-metrics-to-financial-outcomes.md) |
| What if our forecast is wrong? | Growth Architecture OS | [Scenarios](../scenarios/) and planning assumptions |
| Who owns the next review? | Growth Architecture OS | Agency selection criteria, responsibilities, and [quality reviews](../01-case-studies/np-digital-paid-media-reset.md) |
| What should we test first? | Growth Architecture OS | [Conversion rate optimization (CRO) playbook](../03-playbooks/cro-roadmap-playbook.md) and cases |
| Do sales and marketing count the same thing? | Growth Architecture OS | [Funnel definitions](../07-data-dictionaries/funnel-definitions.md), data dictionaries, and measurement cases |
| When do we revisit the decision? | Growth Architecture OS | [First 90 days](../03-playbooks/first-90-days.md) and operating reviews |
| What should the next brief carry forward? | Marketing Ops Playbooks | The original brief, the plan, what ran, and what the team learned |

## Intelligence

A preview lets the team check a proposed change. A write can change a file or a setting within the limits of the operation.

| Capability | Owner | Effect |
|---|---|---|
| Intelligence briefing | Marketing Intelligence Agent | Read sources and summarize findings |
| Health scanning | Marketing Intelligence Agent | Read only |
| File-organization preview | Marketing Intelligence Agent | Propose a change |
| Bounded file organization | Marketing Intelligence Agent | Apply the approved file changes after confirmation |
| System audit | Marketing Intelligence Agent | Read only |
| Capability discovery | Marketing Intelligence Agent | Read only |
| Structured execution receipts | Marketing Intelligence Agent | Record what ran |

## Marketing execution

| Capability | Owner | Effect |
|---|---|---|
| Gmail rule preview | Marketing Ops Toolkit | Read only |
| Campaign health audit | Marketing Ops Toolkit | Read only |
| Reviewed inbox-rule application | Marketing Ops Toolkit | Limited write |
| Local processing-state reset | Marketing Ops Toolkit | Limited write |
| Executive brief write | Marketing Ops Toolkit | Limited write |
| Audit snapshot write | Marketing Ops Toolkit | Limited write |
| Recommendation export | Marketing Ops Toolkit | Limited write |

## Methods and diagnostics

| Capability | Owner |
|---|---|
| Validate campaign tracking parameters against the UTM naming rules | Marketing Ops Playbooks |
| Funnel-data validation | Marketing Ops Playbooks |
| Data sanity checks | Marketing Ops Playbooks |
| Negative-keyword classification | Marketing Ops Playbooks |
| Performance-media diagnosis | Marketing Ops Playbooks |
| CRO test planning | Marketing Ops Playbooks |
| Compare customer lifetime value with acquisition cost (LTV/CAC) | Marketing Ops Playbooks |
| Competitive analysis | Marketing Ops Playbooks |
| Full-cycle learning brief | Marketing Ops Playbooks |

## Context and implementation

| Capability | Owner |
|---|---|
| Structured brand context | Brand Context System |
| Source provenance | Brand Context System |
| Use AI to extract design specifications from approved sources | Brand Context System |
| Canonical design tokens | Brand Context System |
| Generate CSS variables for stylesheets | Brand Context System |
| Component contracts | Brand Context System |
| Validate source context and the manifest | Brand Context System |

## Publication and security

| Capability | Owner |
|---|---|
| Explicit export decisions | Private-to-Public Release Gate |
| Public overlay allowlisting | Private-to-Public Release Gate |
| Privacy scanning | Private-to-Public Release Gate |
| Git-aware drift comparison | Private-to-Public Release Gate |
| Privacy-safe findings | Private-to-Public Release Gate |
| Release pass/fail evidence | Private-to-Public Release Gate |

## How the projects work together

Each project describes what it owns, what it can do, and which changes it can make. Teams can use shared terms, member and capability contracts, structured execution receipts, and synthetic examples to test the work independently.

When one tool needs another’s output, check the [project map](ecosystem-map.md) and [shared contracts](public-federation.md) before connecting them.
