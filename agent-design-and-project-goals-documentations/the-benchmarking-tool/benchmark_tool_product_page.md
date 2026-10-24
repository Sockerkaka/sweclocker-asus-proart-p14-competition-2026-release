# The benchmarking tool "ML-clocker"

It is a tool meant to test hardware performance in various ML related use cases and try to identify bottlenecks or what the machine may be best at working with.

The tool focuses on premiering wide and varied tests with traceable and researcheable performance data over abstract point systems. Trying to use good user experience combined with highly interactive graphs and GUI environments in order to elicit good insight and user retention.

The test should test multiple hardware types, different data sets, models, work loads as well as try to work each case in different hardware settings/challanges.

The program should produce the following after the benchmark is completed:

1. create a results landing page, currently created in html and opened into local browser
   1. this should have interactive elements like filters, selections, modes, etc. and ideally in good colorations and using e.g.  plotly style 3d diagrams, etc.
   2. maybe having some way to highlight obvious bottle necks, etc. maybe slightly coloring sections in red if bottleneck is detected?
   3. Be designed for good onboarding and allow  quick understanding for both new users and power users.
   4. API buttons for e.g. sending the benchmark results to a server.
2. A markdown reports document so that a human readable reports file is saved.
3. A json data set that is used for the html landing page, but also what is sent to the server with API hooks if the user choses so. This should also aid any ML researcher or engineers wanting to use the benchmark data for their own work.

## Compatibility:

AImed to work on Windows, Linux, Mac OS, and others.

*Screenshot omitted from the publication snapshot.*

## The start of the program (see img):

1. Should show the program starting, GUI/landing page is needed.
2. Should have an always visible "start benchmark" button.
3. Should allow selection of where to save results.
4. Current version has an explanation tooltip in a message window, cancel benchmark and a stop now button.
5. It also has an "open report" button and "open results window" button
6. Has a check box for auto open html landing page after the benchmark is complete.

## What current version may lack:

1. Hardware discovery, already coded, but isn't used/isn't visible on the widget.
2. Testing profiles, maybe a scroll window or selecting of saved benchmarking profiles from a program folder.
   1. sub goal: may be to add json or script like benchmark profile files? letting users use backend code hooks or bash/powershell like command hooks be used to create custom benchmarking profiles?
3. Maybe a better layout and/or more relevant to current step info? This has good alpha/demo text but may need to be changed.
4. Maybe adding later on a grid based test suites + benchmark steps completion "green boxes" apart from the "running green bar"
5. Options and settings menu for e.g. safety thresholds, selecting of what types of benchmark tests to run, how many runs, etc. This requires more understanding of what the benchmarking process does.
6. 

# The benchmarking pipeline:

## Goal:

1. big and comprehensive benchmarking of each step and possible bottle neck in ML development and training.
2. 



# The results landing page:

## Intended state:



## Current state:

The current code opens up the following HTML page, a good start for a demo/baseline benchmark test run.

*Screenshot omitted from the publication snapshot.*

It has good layout, but suffers from no real data, no real benchmark direction and lastly from not being able to discuss or glean insights from the data. It also shows how some settings and data has some settings and/or options that are seemingly broken/non functional due to what setting the results are set to, e.g. in Explore the results section, the options under "Prediction statistic" and "Compatible conditions" are almost fully nonfunctional except for when looking at prediction latency, where "Prediction statistic" gains a mean option. This probably means or signifies a need for better direction and goal mindedness for what the results should show, rather than the gui in of itself.

![1792443532389](image/product_statement/1792443532389.png)

The last section seems a bit redundant and acts as a repetition but using the json file showing the same data.

![1792443566342](image/product_statement/1792443566342.png)
