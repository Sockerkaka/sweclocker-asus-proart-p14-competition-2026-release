# The ML-Clocker benchmarking solution package

## What is this?

This is a benchmarking tool and solutions package meant to try and test various computers in order to build a solid baseline for an ml to try and predict how well various hardware + component combinations may perform ML related workloads.

## Problem it tries to solve:

The ability to search, find and then build your own ml machines are hampered by a new growing market demand for heavily specialised algorithms that are easily bottlenecked by multiple hardware limitations.

### Solution proposal:

Create a package that contains:

1. A ML-benchmarking tool, The ML-Clocker
2. Possibility to generate comprehensive and indepth reports that are machine agnostic.
3. Generate benchmark result reports that shows how well different machines/computers may perform on various data sets, sizes, ml models, training, and deployments, as well as various configurations of these.
4. Hooks and backend module that lets hardware enthusiasts upload their results up to aggregate websites, to compare their machines against others.
5. An ML that can train on this and other types of data from e.g. hardware sellers APIs, in order to learn to predict how future components and component combinations may perform.

### How it tries to solve this:

1. Create a benchmarking tool made to create trainable data so that i can train the ML
2. Try to benchmark:
   1. Various steps in ML development and deployment:
      1. Taking in and cleaning data.
      2. Training ML models.
      3. Deploying and running ML models.
      4. Loading and unloading the ML models and their data.
   2. Different ML models:
      1. Starting with smaller/simpler to train models like Random forests, MLP (multi layered perceptrons), and CNN (Convoluted Nerual networks)
      2. Then try to work with intermediate models and/ or unique performance demanding models, maybe G-Splat models as those are a fun thing for my next/future project?
      3. And lastly heavier ML models like LLMs etc.
   3. Many sizes of square data sets:
      1. Series of binary square (2^n * 2^n) types of data sets. e.g. starting and measuring set up to run completion from trivial 2x2 square sets, up until limited by hardware sizes of anything from say 1024x1024 squares up to say 346 410x346 410 squares (120 B paremets in a square, using the proart p16 features as an upper limit and benchmark goal).
   4. Many various shapes of data sets:
      1. Testing of how much eccentricity of rectangular data sets may affect models, both by constant area as well as area loss vs eccentric cases.
      2. Sparse vs dense data sets.
   5. Parallellising and multiprocessing.
      1. Running multiple parallell MLs on their own
   6. Running each benchmark on each instance of device/hardware processing unit:
      1. Running benchmarks/test suites on CPUs
      2. Running benchmarks/test suites on GPUs
      3. Running benchmarks/test suites on NPUs
   7. Running tests both with and without hardware acceleration and/or other hardware features
      1. Running the tests with multi/single thread
      2. With and without hardware acceleration.
      3. With and without tensor-cores/CUDA.

## Why it is built:

I (Sweclocker username Dabaxter) am building this for a competition that Geeks AB (Sweclockers.com) and ASUS announced on 16- Oct-2026. With a hefty Proart P16 with RTX Spark as the prize. I am participating in this contest to, obviously win, but to also learn:

1. Working with LLMs like Codex and Github Copilot as major programming tools, i.e. Vibecoding with its pros and pitfalls.
2. Build a better understanding of how actual deployment of ML models looks like inside code, i do have academic/theoretical knowledge of AI/ML models, I also know little about actual ML deployment.
3. I have little to no knowledge of full stack and/or front + backend dev (more knowledgeable in enclosed game engine programming and single program style coding), and want to gain experience trying to navigate such type of code.
4. This will probably be released on my github as public/opensource under some opensource license  as part of my portfolio unless the project is bought/other things during development.
5. I found this as a fun project to start with and wanted to try and create a sort of do good for the community.
6. I found the idea of trying to create not only a benchmarking tool, but also something that could grow into a future ml tool that helps buyers find the hardware and/or computers that they may need for their ml tasks as a fun project to do.

## What the solution package will contain:

### ML-Clocker benchmarking tool

1. A benchmark tool running on Python. it is meant to be user friendly and present many nice graphs and actual real world values, avoiding abstract point system. It will allow users edit options and change parameters before running the benchmark, but also have a default start profile.
2. The user receives the results in three ways:
   1. HTML based results landing page:
      A nice and easy to understand graphical ui in e.g. HTML, Streamlit or other UX and data insight centric format. letting the user filter, select and move around in graphs and other settings. it mainly focuses on onboarding and clarity for both curious beginners as well as experienced power users, giving tooltips and other aids.
   2. A markdown detailed report:
      once again user centric but also helping more experienced users to find data that not only helps solve identification of bottlenecks but should also give data with high experimental validity, e.g.  aem vs rms, standard deviations, etc. The HTML interactive onboarding report should help making this more comprehensive report less daunting, but also let users have per benchmark saved reports with high clarity, validity and in depth analysis.
   3. The main json data file
      Sstoring everything from each benchmark, using this as the source of truth when building the HTML (open browser and/or generate HTML report should take the json file in as parameter), the markdown report but also have this json file act as the data to send to any web api, if users chooses to do so. It is probably imperative that the json avoids any type of private info about the user but also would probably need a way to generate a unique identifying key of the machine, so that any website statistics data, avoids skewing data due to a single computer sending hundreds of reports. the webside backend should have a way to be able to store reports from computers based on the computers as unique identifying keys, while avoiding doxxing users.

### Unified benchmark results and statistics website tools.

1. A web API hook system that let's websites like e.g. "sweclockers.se" be able to have a hook where this code can send non doxxing result data to a server, so that it can create statistis over multiple benchmarks.

### The ML based hardware/computer performance predictor.

1. The product selector ML model.
   A library with an ml made to train and work on the benchmark data, but also be able to try and inference/predict how well other computers may perform based on their hardware. This is the hardest feature set to solve as it probably must try and not only train on a probably at first very limited data set. but also try and find ways to:
2. 1. have a select laptop/ml computer model and then try to find their data based on manufacturer APIs
   2. also maybe have a select cpu, ram, gpu and maybe even other hardware, and then try to find those and their stats on manufacturer sites.
   3. Then try to infer what values or tech it should read/dataclean through, avoiding salespitch values and try to understand what/how various spec values/names affects the results...
   4. Then try to predict performance of all of these considerations.

### H hypothesis research package and ways to test these

1. Try and solve some research questions/H hypothesises based on ML and hardware bottlenecks and their relationsships with different ML-models and "data set shapes". See research questions sections to be created later on.
2. Maybe try and expand this project to also benchmark "gaming related bottlenecks" and compare those with the ML bottlenecks? I do think there is some research value in understanding the differences and how to unify hardware towards being better at both gaming and ML but those are far in the future research concepts.

# How the project started:

I started with the project on the same day (16 - OCT -2026) the competition was announced, huge luck on my part to find it.

My starting point: I just started an MLOps engineering education focusing on development and deployment of custom ML models. I have just completed an introductory Python course on the 15th and saw this competition the day after. This computer would be the ideal dream work station for me  to complete the 2.5 years machine learning program. I am currently working away from home as my kitchen has been under renovation since february. I am coding on a tiny Arm based laptop.

## Tools of the trade:

I have chatgpt with pro subscription and am using Codex standalone app, and the in ide codex tool as well for the project. I also have the student edition of Github copilot as a strong secondary vibecoding tool. I am working on VSCode with Python as the main programming language and am tracking my project in a git repository.


# Research value from the project:
