# =====================================================================
#  Part 2 - Introduction to Probability Distributions
#  Companion R script: the R version of every Excel example.
#
#  The numbers match the slides: "R2.05" here is the code box labelled
#  "R2.05" in the deck, placed right after the matching Excel slide.
#
#  Data: No data file is needed: every example uses the numbers on the slides.
#  Only base R is needed.
#
#  How to use: open in RStudio and run line by line
#  (Ctrl + Enter on Windows, Cmd + Enter on Mac).
#  Set the working folder to the folder that holds students.xlsx:
#  Session > Set Working Directory > To Source File Location.
# =====================================================================


# ---------------------------------------------------------------------
# R2.01 - The Binomial Distribution
# ---------------------------------------------------------------------
# P(exactly 2 heads in 10 tosses), p = 0.5
# =BINOM.DIST(2, 10, 0.5, FALSE)
dbinom(2, size = 10, prob = 0.5)
#> [1] 0.04394531

# P(2 heads or fewer): =BINOM.DIST(2, 10, 0.5, TRUE)
pbinom(2, size = 10, prob = 0.5)
#> [1] 0.0546875

# The whole distribution as a bar chart
probs <- dbinom(0:10, size = 10, prob = 0.5)
barplot(probs, names.arg = 0:10, col = "steelblue",
        main = "Binomial: n = 10, p = 0.5",
        xlab = "Number of heads")

# Car factory example: n = 80 cars, p = 0.02
dbinom(2, 80, 0.02)       # exactly 2 defective
#> [1] 0.2614454
pbinom(1, 80, 0.02)       # less than 2
#> [1] 0.5229735
1 - pbinom(2, 80, 0.02)   # more than 2
#> [1] 0.2155811
dbinom(0, 80, 0.02)       # no defects
#> [1] 0.1986489

# ---------------------------------------------------------------------
# R2.02 - The Poisson Distribution
# ---------------------------------------------------------------------
# P(X = 15), rate 20: =POISSON.DIST(15, 20, FALSE)
dpois(15, lambda = 20)
#> [1] 0.05164885

# P(X <= 15): =POISSON.DIST(15, 20, TRUE)
ppois(15, lambda = 20)
#> [1] 0.1565131

# The distribution as a bar chart
barplot(dpois(0:40, lambda = 20), names.arg = 0:40,
        col = "steelblue", main = "Poisson: lambda = 20",
        xlab = "Number of events")

# Call center: 1000 calls/hour, capacity 1100
# P(more than 1100 calls) = 1 - P(X <= 1100)
1 - ppois(1100, lambda = 1000)
#> [1] 0.000867641

# ---------------------------------------------------------------------
# R2.03 - Checking the Empirical Rule Example
# ---------------------------------------------------------------------
mu <- 74;  sigma <- 8;  n <- 280

# z-scores for 58 and 90
(58 - mu) / sigma
#> [1] -2
(90 - mu) / sigma
#> [1] 2

# (a) Between 58 and 90: area under the normal curve
p_between <- pnorm(90, mu, sigma) - pnorm(58, mu, sigma)
p_between
#> [1] 0.9544997
p_between * n            # number of students
#> [1] 267.2599

# (b) Higher than 90
p_above <- 1 - pnorm(90, mu, sigma)
p_above
#> [1] 0.02275013
p_above * n
#> [1] 6.370037

# ---------------------------------------------------------------------
# R2.04 - Computing Z-Scores
# ---------------------------------------------------------------------
# Khalid's z-scores
(90 - 70) / 10       # Python exam
#> [1] 2
(90 - 80) / 10       # Database exam
#> [1] 1

# z-scores for a whole set of exam marks
marks <- c(55, 62, 70, 74, 81, 90)
z <- (marks - mean(marks)) / sd(marks)
round(z, 2)
#> [1] -1.34 -0.79 -0.16  0.16  0.71  1.42

# scale() gives the same z-scores in one step
round(as.vector(scale(marks)), 2)
#> [1] -1.34 -0.79 -0.16  0.16  0.71  1.42

# Which mark is furthest from the mean?
marks[which.max(abs(z))]
#> [1] 90

# ---------------------------------------------------------------------
# R2.05 - Replacing the Z-Table
# ---------------------------------------------------------------------
# pnorm(z) gives the area to the LEFT of z (the Z-table value)
pnorm(0.83)
#> [1] 0.7967306

# Exam example: mean 70, sd 6, score 75
z <- (75 - 70) / 6
z
#> [1] 0.8333333
pnorm(z)          # P(score below 75)
#> [1] 0.7976716
1 - pnorm(z)      # P(score above 75)
#> [1] 0.2023284

# Any other z values, no table needed
pnorm(-2.33)
#> [1] 0.009903076
pnorm(1.25)
#> [1] 0.8943502

# The reverse: which z has 97.5% of the area to its left?
qnorm(0.975)
#> [1] 1.959964

# ---------------------------------------------------------------------
# R2.06 - Normal Probabilities (NORM.DIST)
# ---------------------------------------------------------------------
# =NORM.DIST(75, 70, 6, TRUE)
pnorm(75, mean = 70, sd = 6)
#> [1] 0.7976716

# P(score > 75), two ways
1 - pnorm(75, mean = 70, sd = 6)
#> [1] 0.2023284
pnorm(75, mean = 70, sd = 6, lower.tail = FALSE)
#> [1] 0.2023284

# P(score > 90)
1 - pnorm(90, mean = 70, sd = 6)
#> [1] 0.0004290603

# =NORM.INV(0.9, 70, 6): the 90th percentile
qnorm(0.90, mean = 70, sd = 6)
#> [1] 77.68931

# Draw the curve and shade P(score > 75)
curve(dnorm(x, 70, 6), from = 50, to = 90,
      main = "P(score > 75)", xlab = "Score", ylab = "")
xs <- seq(75, 90, length.out = 100)
polygon(c(75, xs, 90), c(0, dnorm(xs, 70, 6), 0),
        col = "darkorange")
