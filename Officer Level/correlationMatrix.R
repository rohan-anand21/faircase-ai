library(here)

here()


df <- read.csv(here("binsPeopleAllegations.csv"))

library(metan)

corr <- corr_coef(df,method="kendall",use="pairwise.complete.obs")

plot(corr)