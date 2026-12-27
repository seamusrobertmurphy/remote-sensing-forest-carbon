# Remote Sensing for Forest Carbon Accounting

## Contents

| | Chapter | Scope |
|---|---|---|
| 1 | [Area](01-area) | Boundaries and positional accuracy |
| 2 | [Field Measurement](02-field-measurement) | Plot design, airborne lidar |
| 3 | [Classification](03-classification) | Reflectance and activity data |
| 4 | [Biomass](04-biomass) | Allometry, calibration and validation |
| 5 | [Emissions](05-emissions) | Baselines and emission factors |
| 6 | [Additionality](06-additionality) | Financial feasibility |
| 7 | [Risk](07-risk) | Disturbance screening, risk mapping |
| 8 | [Uncertainty](08-uncertainty) | Monte Carlo error propagation |
| 9 | [Safeguards](09-safeguards) | Social and environmental safeguards |
| A | [Statistical Primers](A1-primers) | Intervals, Monte Carlo methods |
| B | [Reproducibility](A2-reproducibility) | Runtimes, data protocols, registries |

## Setup

Tested with R 4.6.2 and Quarto 1.11.9.

```r
install.packages(c("knitr", "rmarkdown", "terra", "sf", "lwgeom", "dplyr",
                   "ggplot2", "ranger", "randomForest", "caret", "CAST", "blockCV",
                   "spatstat.geom", "lidR", "RCSF", "ForestTools"))
```

```sh
git clone https://github.com/seamusrobertmurphy/remote-sensing-forest-carbon.git
cd remote-sensing-forest-carbon
quarto render
```

## Licence

GPL-3.0. NEON data are CC BY 4.0.
