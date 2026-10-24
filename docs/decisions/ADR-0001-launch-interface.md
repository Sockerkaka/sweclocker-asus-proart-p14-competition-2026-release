# ADR-0001: retain the current launcher and offline HTML reports

Status: **Accepted by Project Maintainer, 2026-10-19**, after DOC-ALIGN-01 D1 review.
Owner: Project Maintainer. Scope: interface choice; this ADR changes no application behavior.

## Context and options

M4B implements a Tk starting interface around one child worker; M4A renders saved
evidence as a self-contained HTML report. Project Maintainer reported that the experience works well.
A browser-based starting page was discussed as a possibility, not approved implementation.

| Option | User value / maintenance | Lifecycle, portability and delivery cost |
| --- | --- | --- |
| A: retain thin Tk controls and offline HTML | Existing default run, progress/cancellation and rich reports; two complementary surfaces sharing services | Existing supervision, no web service; Tk/browser checks remain distinct and packaging is platform-specific; lowest migration cost |
| B: later localhost browser UI | Could unify configuration and results; adds frontend/backend coordination | Requires bounded local service startup/shutdown, job ownership and protected local requests; browser portability does not remove backend packaging/testing; highest near-term migration cost |
| C: minimal launch-only mechanism and static reports | Smaller starting surface, fewer controls | Clear running/failure feedback and cancellation still need a deliberate solution; replacement costs work and may remove useful feedback |

## Decision and consequences

Retain **A**. Project Maintainer's instruction is to keep the current launcher and change it only
when a demonstrated need justifies change. This is accepted for the present benchmark
and competition stage, not an irrevocable choice for every future version.

The [M4B contract](../m4b_desktop_design.md) owns native controls, worker/session lifecycle
and outcomes; the [M4A contract](../m4a_report_viewer_design.md) owns offline report behavior.
Keep computation and report policy in their existing services. Do not create a second
benchmark engine to support a different interface.

A static HTML file cannot directly execute the existing Python benchmark. A localhost
interface could execute it on the user's machine; ordinary server-side execution measures
the server unless a separate client execution architecture is designed. No backend,
framework, hosted execution, UI migration or new dependency is authorized by this ADR.

## Revisit trigger

An observed usability limitation, accessibility/platform requirement or approved workflow
that the present launcher cannot reasonably support may trigger a new decision. Record
the concrete need, alternatives, migration/testing cost and effect on release priorities
before approving a change. More features in a wishlist alone are not evidence to migrate.

Current evidence is bounded: owner-reported success and historical M4 checks do not
certify clean-machine installation, every chart interaction, accessibility or Linux/macOS.
The [task tree](../../agent-design-and-project-goals-documentations/task_tree.md) owns
review status; historical [M4B evidence](../../diary/sessions/2026-10-19-m4b.md) is preserved.
