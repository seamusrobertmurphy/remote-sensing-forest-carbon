# Code Task Request

Written on 2026-12-31 for the Mac, which does the code, the chunk options, the table and page style and the render setup. The Ubuntu machine does the prose, the chapter structure, the Word files and the website. Every item below waits for Seamus's yes before any file changes.

## Current State

1. The clone is at `/Volumes/PortableSSD/Github/remote-sensing-forest-carbon`. On 2026-12-31 it was pulled to commit `2cffeb2` with nothing uncommitted.
2. The website was last published by the Ubuntu machine on 2026-12-28 at 19:22. It carries the format settings of Spatial Data Science, the good practice opening and the software stack figure.
3. The live area chapter shows 18 R and Python tab groups, with output and both Python figures. The Ubuntu machine therefore has the Python packages.
4. `01-area/markdowns/positional-accuracy.qmd` grew by 182 lines on the Ubuntu machine since the Mac last edited it. Re-read it before any edit.
5. `archive/style/styles.scss` is no longer loaded by the website. Its table rules are unused.
6. On the website, a data frame printed by a chunk appears as plain console text. `archive/style/_tables.qmd` draws a table only for Word.

## Waiting Proposals

Each proposal was tested or drafted on 2026-12-28 and none is applied.

### Table Style

His words were "The formatting of the fucking tables need to be consistent and standardized, left aligned for fuck's sake, and smaller than the report text." Earlier he said "Minimal is more with table borders" and asked for text "reduced in size by 2 factors or something, 2 levels".

The proposal has three parts.

1. One short stylesheet is added to the website theme, after `cosmo`. It sets every table left aligned, at one text size below the body text, with three thin grey lines at the top, under the header and at the bottom.
2. A data frame printed by an R chunk is drawn on the website as an ordinary page table, through `knitr::kable()`. The stylesheet then reaches it. The `flextable` drawing stays for Word only, because the website places a `flextable` table in a sealed box that no stylesheet reaches.
3. A data frame printed in a Python tab is drawn the same way, as a page table.

The body text is 17 pixels under the present theme. The table size is his to choose, see Open Questions.

### Native Python

His words were "The Python will be separate from reticulate. We use reticulate to connect to the Earth Engine API using RGEE." and "It's just directly feed in the Python kernel 3.12 or whatever it is."

The proposal moves the 18 Python chunks of the area chapter into a second file, `01-area/markdowns/01-area-python.qmd`, which runs on the Python 3.12 kernel through Jupyter. Each Python tab of the chapter then pulls its cell from that file with an `embed` line. The `py_ready` lines leave the R `setup` chunk.

A scratch book on 2026-12-28 proved the method. The cells ran on `/opt/local/bin/python3`, version 3.12.16, with no `reticulate` loaded, and kept their variables from cell to cell.

Two problems remain before it is applied.

1. The embed writes the full local path of the Python file into the page. The setting `notebook-links: false` did not remove it. A fix is needed before any publish.
2. The Ubuntu machine needs Jupyter, or its renders fail on the Python file.

### Hidden Chunks

His words were "We need to hide a lot of the chunks behind the scenes under the hood and like visualize only the ones that are interesting to the client." and "there's 1, 2, 3 Python or chunks directly after each other with no text in between."

The proposal gives each of the 35 R chunks of the area chapter one of three settings. Shown means folded code with output. Output only means the result with no code panel. Hidden means the chunk runs and nothing appears. A list of all 35 chunks with a proposed setting is the first thing to show him.

## Next Tasks

1. Table style, as proposed above, on the area chapter first, shown to him as screenshots before the other chapters.
2. The list of 35 chunks with a proposed setting each, then the settings once he approves the list.
3. Native Python, once the two problems above are solved.
4. Python tabs for chapters 2 to 9. Not started.
5. Run the area chapter in his Posit Cloud project, `https://posit.cloud/content/13568017`.
6. Drop `05-emissions/data/chilwa_dem.tif` into the `lidar-rs` playground and report what it returns. Not yet approved.
7. Natural disturbance code for the placeholders in chapters 5 and 7. Waits for his choice of data series.

## Ubuntu Items

These came up on the Mac and belong to the Ubuntu machine, because they change prose or structure.

1. Chapter order. "We were going to look at coordinates first", "Just like in the spatial data science." The area chapter still opens with Open Source Foundations, Four Areas and Input Data, and reaches Coordinate Systems seventh.
2. Tables 1.1 and 1.2. "They seem funny that they're not merged together in some bigger table." and "We don't do anything about Python."
3. The North Carolina map. "I don't know why that's there. Is it there because there's a site there?" No project site is there. The county file ships with `sf` and is the example Spatial Data Science opens with.
4. Density. "I really have to sit with this chapter because it's already too dense."

## Open Questions

Ask each one only when its task starts.

1. Table text size. Body text is 17 pixels. Two steps down on the usual scale is 14 pixels. Is 14 right, or smaller?
2. Hidden chunks. Should the eight `-numbers` helper chunks, which only compute values quoted in the prose, all be hidden?
3. Review. The Mac no longer publishes. Does he review Mac changes from screenshots, or does the Ubuntu machine publish after each Mac push?
4. Natural disturbance. Canada 1990 to 2024, or the Creek Fire?
5. Setup chunk. Which of his older setup chunks comes over, and into which chapter?
