# Human release review checklist

For Project Maintainer · prepared 2026-10-28 · supporting guide for the private 2026-10-25 release candidate.

This guide turns the [release packet&#39;s remaining review](README.md#remaining-review--owner-project-maintainer)
into manageable steps. The [task tree](../../../agent-design-and-project-goals-documentations/task_tree.md)
remains the project status authority. Nothing is checked until you actually do it. A failure
or “not tested” is useful evidence; send it to Codex rather than trying to repair code yourself.

You can do the sections over several sessions. Start with the saved reports if you prefer a
no-benchmark first step. The GUI steps are local and you control the mouse. No screen sharing,
account access, publication, upload or submission is necessary for these checks.

## Before you start: know what you are reviewing

- [X] Read the short [release candidate overview](README.md) and this checklist. The candidate
  is a private Windows x64 preview, not a public release.
- [X] Locate the [candidate ZIP](../../../dist/release-2026-10-25-r3/HardwareBenchmark-Windows-x64.zip)
  and the [candidate identity](../../../diary/artifacts/release-2026-10-25/candidate.json).
  The recorded ZIP SHA-256 is `5f22e8a13542260ab6cc70abe8ba2fc0f3a84ab706f189de39324c5815c075ef`.
  Codex checked it against the local ZIP on 2026-10-28. Candidate identity is base revision
  `private-revision-028` **plus** the [source repair patch](source-repair.patch), not the revision alone.
- [X] Choose where to write notes: copy the observation template at the end into your own
  document or send notes directly in the chat. You can leave a check untested if you do not
  have a suitable device, reader, browser feature or time.
- [X] Record your Windows version, display scaling, browser/version and review date. This is
  necessary to interpret visual problems. You do not need to disclose a private path publicly.

Windows 11 Home: Ver. 25H2 26200.9711

Display: 2304x1536

Browser: FIrefox Version 158.0.1 (64-bit) run at both full size and smaller scale.

Also used built in VSCode browser, it having per auto, smaller scales on the rports viewed inside there, no large discrepancies noted aginst that and default browser.

Review date: 29 - Oct - 2026

**Status key:** pass = expected result observed; fail = unexpected result observed;
not tested = not attempted or could not be assessed. Record partial completion as such.

## 1. Review the existing offline reports first

These are saved files. Opening them should not run the benchmark. Use your normal browser;
no server is needed.

- [X] Open the [final random-forest report](../../../benchmark_results/release-2026-10-25/final-rf/reports/report.html).

### first overview Random Forest

Start of the document is okay albeit a little bland/obtuse to understand at first. there is a risk that the formatted string is focused on using very few size samples, and seems like it assumes only limited test trials/runs. this is probably a problem if the reports lacks scalability.

*Screenshot omitted from the publication snapshot.*

I feel some sort of preapologetic text living inside the test report still focusing on reminding the reader about this being an incomplete version while still being a non distributed alpha build. Combined with messy presentation of hardware and/or versioning of the program code makes it all very messy to trace/read what would perhaps feel more relevant? It is good to have python code version visible, somewhere, but maybe not as the number one item in the hardware tab?

I cannot really evaluate how the graphs are working as they feel to small in sample sizes to actually discern:

![1793223669325](image/human-release-review/1793223669325.png)

e.g. i think that checkboxes to remove each data set size is currently entirely superfluous as they simply makes half the graph empty (Compare the following with above):

![1793223606888](image/human-release-review/1793223606888.png)

The graph control seems to be made to control all of the graphs simultaneously and only helps make it harder to scroll between graphs and see which setting seems related to what graph.  I don't think having many controls for all graphs is the right way to go, neither is adding menu items that are empty at the start and maybe not even needed, e.g. the "compatibility group" selector only has a single item, there is little to no use in having checkboxes for 2-3 data set sizes, and  i think a "just enough" controls, and having "one set of controls" per graph is probably better, especially if the set of controls varies for each graph as that would actually help aid visual distinction betweenotherwise similar graphs. another discovery may be to maybe see if we should use colors or other ways to hep discern between graphs and avoid eye fatigue from having many similar graphical artefacts next to each other?

![1793224027439](image/human-release-review/1793224027439.png)

This graph has its check box "Show within-trial prediction calls" selected and gives off a more interesting picture compared to its neighboring graphs thanks to that, now i understand that if we would have say hundreds of runs and such it could be good to have the option to deselect the empty circles, but could we maybe have other ways to visualize the multiple data points? dumbell/handle bar diagrams with say percentiles? having each run being offset to the side with some tiny pixels? maybe hourglass representation of the densities of the runs?  otherwise i'd see the value of having this diagram show say, all the samples on by default as it instantly shows visual distinction from the pther graphs and then maybe have a checkbox to hide each sample being  closer/adjacent to the graph.

![1793224370646](image/human-release-review/1793224370646.png)

This was a bit hard to evaluate at first but then reading the table under i could understand it better. I think this graph is currently worthless for now unless we can prove some actual differentiation of values happening from larger data sets, or other types of tests/trials setups. e.g. maybe if we track each training run/iteration and then show how their training speeds differ by size or other features? not really benchmark related per see, but i cannot really brainstorm any other usage from this diagram as it is. it only eats space, better handled by the table data under it.

They are a good start and may need to have more data before i can evaluate if they feel like being samey/repetition of eachother? maybe planning to pack in similar/basically same type of data in same graphs may be viablelater on? currently they look roughly like the same graph repeated three times. even though they clearly aren't.

Looks in general better in the every planned trial table compared to CNN equivalent. This needs to exist inside a scrollable pane when handling larger amounts of trials:
![1793217393897](image/human-release-review/1793217393897.png)

as well as in the "Which observations do the statistics summarize?" table:

![1793217556714](image/human-release-review/1793217556714.png)

Here comes the worst part in both reports. Both contains large JSON excerpts inside their bottom parts, and i would reject that. The more experienced users receives the json files with the report and can search through it themselves, and the point of this report is to onboard and make users, especially beginners feel more empowered by actionable and human friendly data representation, having copy pasted json text defeats that purpose in any way or form.
*Screenshot omitted from the publication snapshot.*		

![1793218492707](image/human-release-review/1793218492707.png)

This doesn't help anyone and if they want to read the json files, they have direct access to them in the same folder the html report lands in as well as using the open reports folder in the program itself.


- [X] Open the [final CNN report](../../../benchmark_results/release-2026-10-25/final-cnn/reports/report.html).

### first overview CNN

Has a slightly more appealing stat on the report using green bars for each trial run to showcase their times, but this should maybe live inside the "recorded trials" section slightly lower down or maybe even at the end of the report?
![1793218274558](image/human-release-review/1793218274558.png)

Again there is the problem of scalability if the reports should survive e.g. displaying 100 trials or more. It seems like the previous format with a fold out pane would probably be more survivable if it had a scrollable side bar on it compared to this version?
This also showcases a potential problem with the trials run, I think i would prefer having the trials run at a per size/per trial basis, i.e. having all three size-128-trial run together and then run the size-256-trials after, I don't know if there is any value in separating the trials per scale and honestly it is a bit confusing if each sized group aren't named or sorted as similar.

it also makes the tables and graphs harder to track as we cannot easily compare same sizes of trials being next to each other, e.g. compare the green bars in the above image, being interchanged in size and scales, similarily for the char structured table, making comparision of similar trials harder as they aren't naturally adjacent or grouped.

The char formatted table is uglier than the random forest equivalents.
Lastly again i would reject the inclusion of raw json text into the reports, as it defeats the reports purposes of making that data visually appealing and interesting.
![1793219254661](image/human-release-review/1793219254661.png)


I think that most negative indications stems from 2 main problems:

1. The benchmark has been fragmented into 3 separate benchmarks.
2. The trials in each are too rigid in settings (three test data sizes hardcoded and then selected in checkboxes are to limiting) small and limited in telemetry and test data to either matter or even require any sort of script based or editable scalability the gui layouts as well as the resulting reports seems to have become to rigid and hard to evaluate as we only can test so few and limited options each run.


- [ ] In each, read the introduction and explain in your own words what was measured and what
  the result does **not** establish. Note unclear terms or claims.

### RF experiment:

First it's hard to determine what it has done and what was tested. ok, "LOCAL SAVED EVIDENCE · RF EXPERIMENT" and  "Release acceptance" doesn't sound like a benchmark was done and more like academic and/or legal jargon. It seems to be text facing you and me as developers and not any users. It is prettier but cold and unwelcoming for beginners.

"How do training size and repeated fresh fits affect RF training time, prediction time and held-out quality?" 

Sounds like a specific and singular H1 based question. it helps focus the user on what the current benchmark does, but may also be an artefact that limits the scope and scalability. if we use a scriptable benchmark procedure and add on future telemetry, then how well does this text survive?.

"**6 / 6 successful trials included**Selected training rows: 1024, 4096. Requested trials per size: 3. Varied: Training rows (nested prefixes); Independent fresh-fit repetition. Fixed: 16 float32 features; PCG64 seeds 42/43; 2048 held-out rows; 32 trees, depth ≤ 8, model seed 314159 and n_jobs=1; one untimed prediction warmup and five measured calls per trial.

Each trial constructs and trains a fresh model. Prediction calls reuse that model. The held-out quality score and training-majority baseline are separate from speed."

Okay we now get some wall of text and details about the trials and experimental setup, great as it helps the user understand somewhat what the text is more about, not so great when it rams everything into such a big obtuse block of words and values. It also shows again being made to be non scalable. what happens if the test has ten different sizes? what if another data set batch uses float16 data, or athird uses int8? should seeds live here in the trial related procedure or maybe elsewhere? maybe in a global Benchmark settings part of the report? Should the data set batchdetails  live in the same text as the ml model description or in the trial set up? perhaps ideally the report should have some way to show each ML model trial related data in a way that could maybe have some sort of structure of:

Trial preface = data set batch used + ML model used + relevant setup for the trial + number of runs

And then have the data from each trial runs aggreagated and formatted after that? Avoiding problems like having to much duplicated text and/or same data repeated multiple times. here i could see using the expandeable windows in a nested structure if needed in order to keep the report shorter and more navigable. Otherwise to try and keep overall  settings data and descriptions of used data sets/ML-models closer to the top of the report and then add helpful descriptions and more trials related info nearer the relevant trials sections and inside expandable windows?

I think that the user should be able to see and first understand "what did the benchmark do and what types of ml models have been run and maybe what they are." and then near each benchmark and the related result graphs + tables have text explaining "what the tests are actually evaluating" and any possible hypothesises and researchable questions being added next to the actual results shown, not at the top.

The user progression through a report should probably be answering the following questions in the following order:

1. Okay what did the program do, and what am i looking at? (As soon as the user sees the title at the top of the landing page/html report)
2. What are the overall steps done and how is the report structured? (As soon as the user starts scrolling, i'd suggest a structuring of the report that follows the same scalability as the script based profiles structure and formatting)
3. Which current section am i looking at and where can i find the relevant settings/pre benchmark data tied to it? (each trial/testsuite related section of the report in general, probably premiering a "show results  clearly first, then have auxilliary data and info as expandable augmentation")
4. how do i differentiate one section from another?
5. How can i read up about waht this specific ml-model and/or data sets was meant to stresstest/discover in this trial? (again perhaps using expandable windows for the auxiliary data)
6. Where can i compare similar but differently run/structured tests? (A bit harder to answer but may show evidence on maybe being able to add together results from different benchmarks into later summary sections? maybe another future script feature?)
7. Where can i read the summary and see summarized results from the overall benchmark? (Probably near the end)
8. Where can i read the procedures done and integrity/validity/quality/evidencing of this report? (I'd add this at the very bottom of the html report as well as the markdown report, apart from having a alpha/beta wording added to the very tops of the reports and/or gui windows.)

### Synthetic CNN:

"Synthetic CPU CNN report" and "Individual training observations (seconds). Missing outcomes have no bar." Is actually  better, but also jumps straight into data explanation and understanding potential graphical bugs/artefacts. It also maybe l

- [X] Try each report's visible chart controls, filters and expandable explanations. Check
  whether labels, units, counts, failed/skipped outcomes and quality warnings make sense.

RF has prettier gui and seemingly better use of expandable windows compared to the "Synthethic CPU CNN" report, albeit not as good as the first test benchmark. being reviewed down below.

I am showing below examples of the very first benchmark test report (using a latest run benchmark report created 2026-10-28, generated from the release-2026-10-25-r3 HardwareBenchmark.exe version), which is still part of the current program version (the one that runs from the first launcher gui window), shown here:

*Screenshot omitted from the publication snapshot.*

the follwing images shown in this section is from the first benchmark report and is probably the winner and most beautiful of them all. its three small windows with small test related data is maybe not prctical for later scalability but showcases excellent way to highlight and structure key items to first scan as soon as the report is created. This i like!

The title also has more relateable text and instantly lets the user focus on what was tested and how to read it.

Then it has some small info, identifying the host computer, okay, i can see value in that if it doesn't doxx users sharing reports. then it has a comparision entry with what looks like a hash? a bit confusing, i'd probably add it at the top or at bottom, unless it is more related to say the json file itself? then maybe remove it entirely? i am not sure what its purpose is and having it here may make people start glazing over the text as it seems to be not for humans to read?

"one wuestion three training sizes", great showcase of what the experimental setup is, but why the salespitch title? and why does it seem to only support three training sizes? also where is the question formulation? I think having this only describe what the next inline test/experimentation setup entails would be a better and more scalable way to structure future benchmark runs?

and with opened expandable:

*Screenshot omitted from the publication snapshot.*

I think this shows that it is maybe to early to have explainables as part of the reports yet, as it may be better to first build a solid core, make it scalable with the scripted test benchmarks and then add these as maybe using ml-model code related hooks? Maybe even adding future supprot of having e.g. simple to understand visual aids in form of png files? again probably a future feature to add for now?

There are currently 3 different graphs living inside the same graph controls and visual view, the main problems here are that they are looking samey with same colors and such, but also suffers from having the control items being almost unusable as only 1-2 menu items are relevant to each graph at a time, e.g. only prediction latency has an option for median values as the others only has means. 

Training time:

![1793221878049](image/human-release-review/1793221878049.png)



Prediction latency:

![1793222076062](image/human-release-review/1793222076062.png)

these are great, visually appealing and 

Accuracy vs Baseline:

![1793222002309](image/human-release-review/1793222002309.png)


we also see even here the evidence or clues of  having the test data sizes hardcoded to only three values for rows, Maybe it could have an expandable grid row built into the gui? but at the same time we should probably have some guidelines for making the gui, reports and other things follow a scaleable and script based rules first principle?

The small expandeable window here is probably over explaining the graph:
![1793222460749](image/human-release-review/1793222460749.png)

here is the text itself:
"Time charts use milliseconds (1,000 ms = 1 second).

Their axes start at zero and adjust to the selected cases. A shorter time bar means less time for this exact workload.
Accuracy charts always use a 0–100% scale.

The **median** is the middle prediction time;
the **mean** averages all five calls. Neither is an average of five independent training runs.
Dots show the calls themselves, without an invented confidence interval.

The baseline always chooses the most common training class. Accuracy minus baseline is reported in
 **percentage points (pp)** . For example, 90% vs 50% is +40 pp."

This is probably overkill?


the next section is:

![1793222579486](image/human-release-review/1793222579486.png)

okay-ish table of each test based on relative size.... I think this may be a discovery of trying to formalise what should be presented in such tables? i.e. here we have a better case of shoing the difference in the unit of percentage points (pp), but also what does it tell us when it is directly next to the very two columns that it is a subtraction of? Same with e.g. the status, group and such columns, group here made me wonder if it meant the size of each case was only one test run? is it different from the above, ca. 5 runs? 

I think filling the tables with say nr of training runs, prediction runs, depth of the trees etc, maybe things like cut off points, divergence in each training model, etc. maybe even having standard deviations in say fit, prediction time, accuracies, etc, would add some more to the table.

The expandeable explanation seems to focus only on the status column, and i think that the status columns should instead maybe have more self explanatory state names instead? maybe explaining what accuracy vs baseline means would have been more helpful?


the next bit:

![1793223175944](image/human-release-review/1793223175944.png)

seems okay as alpha/bete debuggable reminders, but maybe not fully ideal as end product test disclaimer? is there any discoverables we can find from this? maybe being able to benchmark cache related variations? track background activities? power state? etc. are these trackable or not?


and once again, a json pasted into the report:

![1793223380718](image/human-release-review/1793223380718.png)

with a small disclaimer text again at the bottom. not bad per see, perhaps among the best places to have a disclaimer text, but again, repetition and having disclaimers inside the gui takes up real estate and also risks creating forgotten strings artefacts afterwards. 


- [X] Navigate using Tab, Shift+Tab and Enter/Space where applicable. Is the focus visible?
  Try a narrow browser window or increased zoom. Note clipped text or inaccessible controls.

Tab and shift tab works and jumps along the focusable/selectable items in the report, but seem to also jump into the browser ribbon menu after reaching e.g. first/last focusable item inside the report. i think that may be a bug as i'd prefer accessing the ribbon menu using e.g. alt and then tab?

The report seems to scale and adapt along the resizing of the windows it scales text, keeps text and rows inside windows, and has a smallest width allowed for the window, all items try to keep proportions and graphs gains side scroll bar when needed, only biggest problem i noticed was the graph menu in the RF experiment report having some text leak at the upper border by default. the string: "Chart selection · tables always show all trials" sits on the pane border. non vital bug and probably not even needed to fix.

- [ ] Record the browser/version, report path, what happened and any screenshots. If you
  cannot assess screen-reader behavior, mark that item not tested rather than passed.

For the earlier M4A viewer specifically, also open the [historical M3 report](../../../benchmark_results/m4a-report.html)
and use its [detailed walkthrough](../../m4a_report_viewer_design.md#acceptance-and-review):

- [ ] Compare the fit chart with the complete results table.
- [ ] Select prediction, switch mean/median and show the five calls. Those calls are samples
  within a trial, not five independent training trials.
- [ ] Hide one size and then all sizes; check the table and empty-state explanation. Reset.
- [ ] Select accuracy and inspect the baseline and percentage-point difference.
- [ ] Expand the beginner and technical sections; try keyboard and narrow-window navigation.
- [ ] If possible, ask a person unfamiliar with the project what the report proves and does
  not prove. Record their confusion. If no new reader is available, mark this part not tested.

**Done for now:** You have notes for both final reports and know which earlier M4A checks
were or were not performed. A clear technical result does not by itself establish usability.




## 2. Extract and open the candidate app

The [desktop quickstart](../../DESKTOP_QUICKSTART.txt) has the original instructions.

- [ ] Close any older benchmark window. In File Explorer, right-click the candidate ZIP and
  choose **Extract All**, then choose a new writable folder. Do not launch directly inside the ZIP.
- [ ] Open the extracted `HardwareBenchmark` folder and run `HardwareBenchmark.exe`. Keep the
  `_internal` folder and the companion executable beside it. The portable preview does not
  require Python or an internet connection.
- [ ] If Windows security software blocks the unsigned preview, stop and record the message;
  do not bypass or disable protection.
- [ ] Check the window fits your display, text is readable, controls can be reached, keyboard
  focus is visible, and resizing does not hide necessary actions. Record scaling and screenshots.
- [ ] Note which app and extracted folder you used. This verifies a fresh extraction on your
  current machine; it does not verify a separate clean computer or another OS.

## 3. Walk through the default benchmark

- [ ] In the main window, find **Start benchmark**, **Cancel**, **Stop now**, **Open report**
  and **Open results folder**. Identify what you expect each control to do.
- [ ] Choose a writable results location, or note the displayed default. The quickstart lists
  `%USERPROFILE%\HardwareBenchmark\Results` as the default. Keep results outside the extracted app.
- [ ] Start the default benchmark once. Observe progress and which stage/size is running.
- [ ] After completion, note the displayed outcome. Open the report and results folder; check
  that the report, Markdown and JSON are present. A run with failures is not a clean success.
- [ ] Record anything confusing, blocked, clipped or different from your expectations. Do not
  use speed or a particular score as a pass requirement.

If the run cannot finish or feels too heavy, stop and record what happened. Do not repeat it
until it succeeds without retaining the failures.

## 4. Review RF and CNN custom-profile windows

Perform the editor checks for both **Custom profiles…** and **Synthetic CPU CNN profiles…**.
Use new names and paths so existing profiles are not overwritten.

- [ ] Open the editor; inspect labels, layout, keyboard access and supported options.
- [ ] Use **Duplicate default**, change a permitted option and **Save custom**. Record the name.
- [ ] Use **Validate and preview**. Note the shown workload, sizes, trials and limitations.
- [ ] Change a setting after preview. Check that the old preview is invalidated and you must
  preview again before running the modified settings.
- [ ] Export the saved profile to a new file and load/import it again. Check the chosen values.
  Use a copy for any invalid-import check; do not damage a real profile.
- [ ] Use **Return to default** and confirm you can return to the normal launcher.
- [ ] Record each result separately for RF and CNN. A missing optional runtime should be
  reported as unavailable, not silently treated as a different workload or device.

For an initial exploratory run, choose one supported size and one trial. Label this a small
walkthrough, not the complete six-trial acceptance example. For the fuller RF example,
choose sizes **1024 and 4096**, three trials each: the preview should show six fits and
30 measured prediction calls. For the fuller CNN example, sizes **128 and 256**, three
trials each, give six trials. The recorded package already has six-trial worker evidence;
your visible walkthrough and its specific scope must still be recorded separately.

- [ ] Run an appropriately bounded RF profile and inspect its progress and result.
- [ ] Run an appropriately bounded CNN profile and inspect its progress and result.
- [ ] For the full six-trial editor check, record the profile, preview counts and final
  coverage for each workload; if not performed, say “not tested.”

## 5. Check stopping behavior in separate runs

Use new, disposable review runs. **Cancel** requests a cooperative stop at an available
boundary; a running fit may take time. **Stop now** terminates the worker and may lose the
active stage. Completed evidence should remain. There is no general hard-timeout guarantee.

- [ ] Start a bounded run, request **Cancel**, and record whether and when the interface
  acknowledges the request, what outcome appears, and which results remain.
- [ ] Start a separate bounded run, use **Stop now**, and record the same observations.
- [ ] Check whether already completed evidence remains and unfinished work is clearly labeled.
  Do not assume that an in-progress stage produced a valid completed measurement.
- [ ] Keep the relevant result/evidence folder and `worker.log` / `worker-details.log` if
  present. Tell Codex the path privately if troubleshooting is needed.

## 6. Review the competition materials

- [ ] Read the [Swedish draft](swedish-draft.md). Correct or confirm personal claims in your
  own words: what you wanted to achieve, what you did, what AI helped with, and what failed.
- [ ] Review the prepared image (omitted from the publication snapshot). It is a table graphic based on saved
  measurements, not a screenshot of the GUI. Decide whether you also want your own GUI images.
- [ ] Check anything you may publish for user names, local file paths, private prompts,
  credentials, personal information and third-party rights. Keep original private evidence.
- [ ] Gather actual AI-provider usage evidence and distinguish local from cloud use. Where
  counters are absent, record what is known and how an estimate would be made. Do not infer
  token counts from elapsed time, benchmark timings or a subscription price.
- [ ] Identify prior work versus work done during the competition period and retain dated
  supporting records. The [project charter](../../../agent-design-and-project-goals-documentations/competition_rules_and_goals.md)
  explains the current project evidence plan; your personal diary remains yours to edit.

## 7. Review backup and recovery

- [ ] Find the [backup record](../../../diary/artifacts/release-2026-10-25/backup.json) and
  [evidence index](../../../diary/artifacts/release-2026-10-25/README.md). They describe the
  preserved candidate, source repair and evidence.
- [ ] Check that important raw evidence, candidate ZIP, source identity/repair, profiles,
  private screenshots and draft materials have a separate backup you control. A local second
  ZIP or an unverified OneDrive icon is not evidence of an independent working backup.
- [ ] When an independent destination is available, copy deliberately and test recovery into
  a new folder without overwriting originals. If unavailable, mark this item not tested.

## 8. Later: official submission and verification

Submission is separate from the local release review. When ready, revisit the
[official terms](https://projekt.sweclockers.com/asus/villkor),
[challenge instructions](https://projekt.sweclockers.com/asus/utmaningen) and
[entry page](https://projekt.sweclockers.com/asus/lamna-in). On 2026-10-28 the published
terms said new entries are accepted through **30 November 2026**, with edits until voting
opens on **1 December**; verify current wording and exact form requirements before acting.
The web-accessible entry page did not expose the loaded form, so its fields are not checked here.

- [ ] Confirm current eligibility, deadlines and Swedish submission requirements.
- [ ] Prepare the text, 1–10 permitted images, tool/hardware descriptions and local/cloud
  token reporting as requested. A video is optional according to the challenge page.
- [ ] Review exactly what will become public and retain a frozen copy. You decide whether
  and when to submit; completing this checklist does not submit anything.
- [ ] Retain supporting evidence for any later organizer verification request.

## Observation template

Copy this once per task or issue, or simply send the information in chat:

```text
Date and task:
Candidate / report:
Windows, display scaling and browser/version:
Status: pass / fail / not tested / partially tested
What I tried:
What I expected:
What actually happened:
What was confusing or inaccessible:
Screenshot, report or evidence path (private if needed):
Anything I could not test:
```

## What Codex can do after your review

Share your notes and relevant private file paths in this chat. Codex can investigate failures,
compare saved evidence, propose fixes, check source/build identity, help prepare sanitized
material and update the existing task records based on the actual observations. Automated
checks and human observations remain separately labeled. Do not mark the whole release or
all accessibility/platform support complete unless the corresponding acceptance evidence exists.
