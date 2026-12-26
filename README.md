# Remote Sensing for Forest Carbon Accounting

Working title, 10 December 2026. A book on building and verifying a forest carbon inventory from remote sensing and field data, read the way an auditor reads it. Uncertainty is the measure used throughout. Each chapter takes one source of error, measures it on public data and shows how to reduce it, with working code in R and Python.

## Reading the Book

The full book is the Word file in this folder, `Remote-Sensing-for-Forest-Carbon-Accounting.docx`. Each chapter also has its own Word file at the top of its folder, such as `01-area/01-area.docx`. Every Word file is rebuilt from the Quarto source each time the book is rendered.

## Chapters

1. `01-area`. Project boundaries and the error in a GPS position.
2. `02-field-measurement`. Plot sampling designs and their risks in field audits, and airborne lidar.
3. `03-classification`. Forest types mapped from Sentinel-2 with accuracy assessment, and the delineation of organic soils, peatlands and wetlands.
4. `04-biomass`. Allometry, its validation, and generic against species-specific equations, ending on a wall-to-wall biomass map and its RMSE.
5. `05-emissions`. Image time series, baseline and emissions modelling, and emission factors, including organic soils, wetlands, fire and non-CO2 gases.
6. `06-additionality`. Net present value, pricing and feasibility, with a comparative property analysis. Not yet written.
7. `07-risk`. Disturbance, risk indexes, reversals and buffer pool designs.
8. `08-uncertainty`. The uncertainty of each earlier chapter compared between the two case studies.
9. `09-safeguards`. A placeholder for social and environmental safeguards, open for a co-author.

The two appendices have their own folders. `A1-primers` holds Appendix A, on statistics, and `A2-automation` holds Appendix B, on reproducibility and version control.

## Chapter Folders

Every chapter folder has the same layout, shown here for `02-field-measurement`.

1. `02-field-measurement.docx` is the latest Word render of the chapter, for reading and comment.
2. `markdowns/02-field-measurement.qmd` is the chapter file. It joins the section files beside it, here `plot-design.qmd` and `airborne-laser.qmd`.
3. `data/` holds the inputs the chapter's code reads, with the R scripts that built them.
4. `archive/`, where a chapter has one, holds superseded drafts and planning notes. The book does not include them.

## Editing Chapters

Co-authors edit a chapter's Word file with Track Changes on, and return a copy named with their initials and the date, such as `04-biomass-AB-2026-12-15.docx`. Each render replaces the Word files, so edits are carried into the markdowns before the book is rendered again. Numbers, tables and figures come from code, so a change to one goes in a comment.

## Other Folders

Everything outside the chapters and appendices sits in `archive/`.

1. `archive/references/` holds the reference list page, `references.qmd`, the citation library, `references.bib`, and the citation style, `apa.csl`.
2. `archive/style/` holds the Word template, `reference.docx`, and the website style, `styles.scss`, that every render uses.
3. `archive/planning/` holds working papers outside the book. These are the nine-chapter outline, `outline.md`, and a summary of the case study data, `case-studies.qmd`. Its `archive/` holds the nineteen-chapter contents of September 2026 and an earlier preface.
4. `archive/training-rspatial/` holds the files of the earlier repository that this one lacked, at their original paths. Its `chapters/` holds that repository's chapter files as they stood before the two were merged.

## Top Folder

`index.qmd` is the Preface. `_quarto.yml` lists the chapters and sets how the book renders. `render.sh` and `_quarto-chapters.yml` produce the Word file for each chapter, as described under Building.

## Data Sources

The chapters run on public data. The main sources are the ForestGEO census of the Smithsonian Conservation Biology Institute plot in Virginia, and the United States Geological Survey lidar flown over it in 2020. Rondonia, on the Amazon frontier in Brazil, supplies a 2022 land cover map, 2,032 validation points and Sentinel-2 imagery, from the `sitsdata` package.

Two case studies are planned to run through every chapter. The first is the Creek Fire of September 2020 at Soaproot Saddle, a site of the National Ecological Observatory Network in the Sierra Nevada of California. It has species measured on permanent plots under lidar flown in 2019, 2021 and 2023. The second is Rondonia, where tree measurements are planned from the Sustainable Landscapes Brazil inventory plots in Jamari National Forest.

## Setup

These steps take a new computer to a rendered copy of the book. Everything is free. The render was tested on Ubuntu 24.04 with R 4.6.2 and Quarto 1.11.9, from a clean copy holding only the packages listed in step 5. The steps have not yet been tested on a Mac or on Windows.

1. Install R 4.6 from <https://cran.r-project.org>. On a Mac, take the build marked `arm64` for Apple silicon, which needs macOS 14 or later. An older Intel Mac takes the build marked `x86_64`.
2. Install Quarto from <https://quarto.org/docs/get-started/>. RStudio, from <https://posit.co/download/rstudio-desktop/>, is optional.
3. Install Git. On a Mac, run `xcode-select --install` in Terminal. On Windows, install Git for Windows from <https://git-scm.com/downloads>. This repository does not use Git LFS.
4. Clone the repository. In Terminal, or in Git Bash on Windows, run the two lines below. In RStudio, choose File, New Project, Version Control, Git, and paste the address.

   ```
   git clone https://github.com/seamusrobertmurphy/remote-sensing-forest-carbon.git
   cd remote-sensing-forest-carbon
   ```

5. Install the R packages. Start R and run the lines below. On a Mac and on Windows, CRAN supplies every package ready built. If R offers to build one from source, decline.

   ```r
   install.packages(c("knitr", "rmarkdown", "terra", "sf", "lwgeom", "dplyr",
                      "ggplot2", "ranger", "randomForest", "caret", "CAST", "blockCV",
                      "spatstat.geom", "lidR", "RCSF", "ForestTools"))
   ```

6. Render the book from the repository folder.

   ```
   quarto render
   ```

7. Open `_book/index.html` in a browser.

The first render runs every chapter's code and took under ten minutes on the test computer. Later renders reuse the results saved in `_freeze/` and take about a minute. No login or token is needed. The files fetched from NEON, Earth Engine and the Planetary Computer are stored in the chapter `data/` folders, and the code skips a download whose file is present. The packages `sits`, `rgee` and `httr` are needed only to fetch those files again.

On Linux, R builds the packages from source. That needs cmake and the system libraries GDAL, GEOS, PROJ, sqlite3, udunits-2, TBB, FFTW, libtiff, X11, OpenGL, OpenSSL and Abseil.

## Building

The book is a Quarto book. `quarto render` alone builds it as a website in `_book/`, with the whole book as one Word file. Quarto writes no Word file per chapter, so run `./render.sh` from this folder instead. It renders the book, copies the full book's Word file here, then renders each chapter alone and puts its Word file in its folder. It needs R, Quarto and the R packages the chapters load. Downloading NEON data needs a free NEON token, kept in `~/.Renviron` as `NEON_TOKEN` and never in this repository.

## Earlier Work

The earlier nineteen-chapter version of this book is archived as release `archive-2026-12-10` of [training-rspatial](https://github.com/seamusrobertmurphy/training-rspatial/releases/tag/archive-2026-12-10). Material is brought across from it chapter by chapter. Its files that this repository lacked sit in `archive/training-rspatial/`.

## Licence

Code and text are released under the GNU General Public License, version 3. NEON data are released by NEON under CC BY 4.0.
