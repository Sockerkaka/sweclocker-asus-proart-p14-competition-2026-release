# US4: Learn what an ML benchmark measures

Status: Draft
Scope: Proposed guided learning experience; release priority to be decided

## User story

As a beginner interested in machine learning,
I want guided explanations and simple comparisons alongside benchmark results,
so that I can understand what the tested ML workload does and interpret its
performance measurements without needing prior ML expertise.

## User context

I may know that ML models learn from data without understanding the difference
between training a model and using it to make predictions.

I learn best when explanations connect a concrete example to something I can
observe. I need manageable steps and clear visuals rather than a large amount
of technical information at once.

## Acceptance criteria

1. **A clear learning objective**
   The guide states what I will learn, such as distinguishing training time
   from prediction time for the included ML workload.

2. **An explained workflow**
   The guide describes the relevant stages, including preparing data, training,
   and prediction where applicable. It identifies which stages the benchmark
   measures and explains unfamiliar terms when first introduced.

3. **A guided comparison**
   I can follow a bounded example using supported configurations, such as
   comparing input sizes. It explains what changes and what stays fixed, then
   invites me to inspect the observed result without promising a particular trend.

4. **Readable evidence**
   Visuals identify their axes, units, and tested configurations. A plain-language
   explanation connects each comparison to the learning objective, and the
   underlying values are available without relying on color alone.

5. **Accurate interpretation**
   Explanations distinguish speed from model quality where quality is measured,
   and do not imply that a faster result is necessarily a better model.
   Illustrative examples are clearly distinguished from actual measurements.

6. **Learning without unnecessary reruns**
   I can revisit explanations with a saved report and reveal additional detail
   when needed. If a measurement failed or is unavailable, the guide explains
   the gap rather than inventing a result to complete the lesson.

## Possible interface choices

- A short walkthrough of the included ML workload.
- Annotated charts and brief explanations beside reported metrics.
- Optional questions such as “What changed when the input grew?”
- Expandable definitions and a small glossary.

These are design options; the acceptance criteria define the outcome.

## Outside this story

- A complete ML course or instruction in building arbitrary models.
- A conversational tutor requiring a cloud service.
- Guaranteed performance trends across different computers.
- Beginner installation and first-run guidance, covered by US1.

## Original human draft

The [original notes from main](original-drafts/main-private-revision-041/US4_as_a_learner_i_want_to_learn_about_ml.md) are preserved verbatim alongside this expanded draft.
