# Digital Heritage Ethics Workflow

All project outputs (ontology, annotated corpus, datasets, pipeline, etc.) should be accompanied
by a completed ethical review appropriate to their risk. Software submitted to the INFINITY
Technical Board must additionally complete this Digital Heritage Ethics Workflow and be
accompanied by a **Digital Heritage Ethics Declaration**.

Consult this workflow at the beginning of the development process and throughout, as a
self-reflection tool for ethical risks and decisions. It applies to every tool, service, and
output. Ethical considerations should be discussed by the whole team, even though developers
lead the technical implementation.

## Steps

You must complete **Step 1 OR Step 2 OR Step 3**, and always **Steps 4 and 5**.

1. **[Ethics Checklist for developers](ethics-checklist.md)** — read throughout development;
   assess whether all 12 checks (across 6 principles) are met.
   - All met → go to Step 4.
   - Not all met → go to Step 2.
2. **Ethics Risks and Best Practice Tool** — https://infinity-ethics.designinformatics.org/.
   Covers the same six principles (Participation and Inclusivity, Transparency, Accountability,
   Trustworthiness, Sustainability, Feasibility and Balance) with associated risks and best
   practices. If a risk is medium/high for your project, check the associated best practices and
   use the resulting checklist as a discussion starting point.
   - All met → go to Step 4.
   - Not met → go to Step 3.
3. **Full Ethics Review** — required if unacceptable ethical risks persist or cannot be
   mitigated. Escalate to the Executive Board using the
   [email template](full-ethics-review-email-template.md) and obtain sign-off. Then go to Step 4.
4. **[Digital Heritage Ethics Declaration](digital-heritage-ethics-declaration.md)** — complete
   and submit to the Technical Board along with this component.
5. **Revisit before every release** — before submitting a new version to the Technical Board,
   revisit the Declaration, ensure it is current, and resubmit.

```
STEP 1  Ethics Checklist for developers ─── all met? ──YES──┐
   │ NO                                                     │
   ▼                                                        │
STEP 2  Ethics Risks and Best Practice Tool ── all met? ──YES┤
   │ NO                                                      │
   ▼                                                         │
STEP 3  Full Ethics Review (Executive Board sign-off) ───────┤
                                                              ▼
                                          STEP 4  Digital Heritage Ethics Declaration
                                                              │
                                                              ▼
                                          STEP 5  Revisit and resubmit with each release
```

Applied to this component: the ontology models a documented, non-contested archaeological
rock-art survey (equipment, acquisition parameters, observations); the main ethical surface is
around the photographic/RTI data's provenance, licensing, and any depicted-site sensitivity —
see the [checklist](ethics-checklist.md) for the concrete questions to answer before release.
