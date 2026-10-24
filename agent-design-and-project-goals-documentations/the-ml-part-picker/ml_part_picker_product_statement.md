# ML based part picker

## Must have before start:

the benchmarking tool must work and create reliable data.
Enough data to train the ML on.
Ways to form and shape the data based on hardware info from benchmarks.

## Product dependencies

A tool to search and find product info from various manufacturers apis in order to build a sort of current market understanding.

## What it should do:

1. Use manufacturer api and/or other resources on the web, order to try and find computers, servers, laptops, hardwares, etc.
2. Using open source/api services on the web as well as the ML-Clockers benchmarking tool in and then try to learn to predict how well various setups can perform ML tasks.

## What it should contain:

1. A program that helps set up and train and/or deploy already trained ML models.
2. It should have backend/API hooks to help use it with e.g. servers already showing e.g. aggregated user benchmarks from the benchmarking tool.
3. Front end that let's users pick and match either complete unit product SKUs available from the web,
4. or use a small "build your own desktop" menu that let's the user select e.g. GPU, CPU, RAM, etc.
   1. Perhaps sorting the results on say first selecting gpu chip, then binning sku/level (i7 vs i9, or RTX -70 vs RTX -90, etc.) and lastly maybe on partner manufacturer?
5. selecting products and/or own parts setups should probably try and predict how well the selected solution can run different types of ML projects....  Maybe by having different ways to show/filter/show how it performs?
6.
