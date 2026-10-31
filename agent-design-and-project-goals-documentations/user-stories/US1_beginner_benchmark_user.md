
# US1: Run my first benchmark and understand the result

Status: Draft
Scope: Proposed beginner experience for the desktop application

## User story

As someone with little technical knowledge,
I want to open the application and run a beginner-friendly benchmark
without installing developer tools or choosing technical settings,
so that I can understand how my computer performs on the included
ML workload and what that result means.

## User context

I may not know what a benchmark measures, how to install Python,
or which settings are appropriate for my computer.

Before starting, I need to understand what the application will do.
Afterward, I need help interpreting the result without having to
understand every technical metric.

## Acceptance criteria

1. **Easy to start**
   The download includes short instructions for opening the application.
   Running the packaged application does not require a terminal,
   a separate Python installation, or manual dependency installation.
2. **A clear first action**
   The opening screen briefly explains the benchmark's purpose and
   provides a prominent “Run benchmark” button with a predefined,
   bounded workload. Advanced configuration is not required.
3. **Predictable behavior**
   Before starting, the application explains that the benchmark uses
   local computing resources, may temporarily slow other applications,
   and saves results locally. Any automatic opening of a report is
   explained in advance.
4. **Visible progress and control**
   While running, the application shows the current stage and offers
   a clearly labeled stop action. It distinguishes completion,
   cancellation, and failure.
5. **An understandable result**
   The report identifies what was tested, explains the main measurements
   in plain language, and states what they do and do not establish.
   It does not present one tested workload as a general rating of
   all local ML performance.
6. **A clear next step**
   After the run, I can open the report and find the saved results.
   If the run fails or cannot proceed, I receive a plain-language
   explanation and an appropriate next step.

## Possible interface choices

- A single prominent start button.
- Short explanations beside unfamiliar terms.
- Technical details available on demand.
- A brief first-run guide if the main screen is not sufficient.

These are design options; the acceptance criteria define the outcome.

## Outside this story

- Advanced benchmark configuration or large experiment batches.
- Detailed ML lessons, covered by the learner story.
- A browser-based execution mode.
- Claims about models or hardware capabilities that were not tested.
