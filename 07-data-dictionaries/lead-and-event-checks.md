# One request, two systems

A contact can arrive from a CRM sync without making a new request. A single form can also reach a measurement platform twice. I check those problems separately before using the count to set a budget.

This example uses fictional IDs. Use test records in a sandbox and keep personal information out of the report.

| Record | Example | What to verify |
| --- | --- | --- |
| Campaign and placement | `spring / newsletter-a` | The source survives the link, redirects, and landing page. |
| Original contact | `C-23` | The person may already exist in Salesforce. Retain valid subscription and privacy choices. |
| Request | `R-41` | Count one completed request. An import or sync alone contributes zero. |
| Consent state | Optional measurement declined | Verify that the choice reaches each relevant destination, including any server-side path. |
| Event | `E-81` | For a permitted event reported through two paths, check that the destination counts it once. |
| Follow-up | `T-59` | Sales has one owner, an action, and the original offer. |
| Opportunity | `O-12` | Count only after sales accepts the opportunity under the agreed definition. |

## How I test it

1. Run a new request, an existing contact’s request, and a sync with no request.
2. Test optional measurement with consent granted, refused, and withdrawn. Check the actual destination and the CRM.
3. Check an email opt-out separately. Confirm the next optional message is suppressed even if a contact merges or a workflow runs again.
4. Compare source, assigned owner, timestamps, and duplicate counts. Record which system first diverged.
5. Only use mature, comparable groups for a [renewal decision](../scenarios/publisher-renewal.md). Attribution assigns credit under a rule. A separate comparison is needed to estimate incremental impact.

[Run the handoff checklist](https://github.com/silvermanjared-web/marketing-ops-playbooks/blob/main/frameworks/lead-handoff.md)
