# Packages the chapters call. Run once in a new environment with source(".devcontainer/packages.R")
if (identical(unname(getOption("repos")["CRAN"]), "@CRAN@")) options(repos = c(CRAN = "https://cloud.r-project.org"))

# Every chapter renders from the committed data with these
core <- c(
  "knitr", "rmarkdown", "quarto", "flextable",             # book build and tables
  "reticulate",                                            # runs the Python tabs beside the R tabs
  "sf", "s2", "lwgeom", "terra", "stars",                  # vector, sphere, ellipsoid, raster and array
  "tmap", "leaflet", "ggplot2", "dplyr",                   # maps, graphics and data frames
  "spatstat.geom", "lidR", "RCSF", "ForestTools",          # stem patterns and airborne laser
  "ranger", "randomForest", "caret", "CAST", "blockCV"     # models and spatial cross-validation
)
# Called only by chunks that rebuild a committed data file or are switched off
extra <- c("sits", "rstac", "httr", "jsonlite", "rgee")    # image cubes, catalogues and Earth Engine

absent <- function(p) p[!vapply(p, requireNamespace, logical(1), quietly = TRUE)]
if (length(absent(core)))  install.packages(absent(core))
if (length(absent(extra))) try(install.packages(absent(extra)))

if (length(absent(core)))  stop("Not installed, ", paste(absent(core), collapse = ", "))
if (length(absent(extra))) message("Optional and not installed, ", paste(absent(extra), collapse = ", "))
message("All ", length(core), " core packages are installed.")
