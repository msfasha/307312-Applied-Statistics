# =====================================================================
#  307312 Applied Statistics for Business
#  Part 2.1 - Introduction to Probability Distributions
#  Companion R script: every R example from the slides.
#
#  The numbers match the slides: "R 2.1.4" here is the code box
#  labelled "R 2.1.4" in the deck, and "Practice 2.1.3" is the
#  practice exercise with the same number (answers in speaker notes).
#
#  Running case: Ma'roof (Marouf) Coffee, Jordan.
#  All numbers are illustrative, for teaching only (not company data).
#
#  How to use: open in Positron and run line by line
#  (Ctrl + Enter on Windows, Cmd + Enter on Mac).
#  Only base R is needed, except R 2.1.18 (package fitdistrplus).
# =====================================================================


# =====================================================================
#  DISCRETE DISTRIBUTIONS
# =====================================================================

# ---------------------------------------------------------------------
# R 2.1.1 - Discrete Uniform case: QC audits one of 6 packing machines
# ---------------------------------------------------------------------
machines <- 1:6                  # the 6 packing machines
p <- 1 / length(machines)        # every machine has the same probability
p                                # P(X = 4)                -> 0.1666667
sum(machines <= 2) * p           # P(X <= 2)               -> 0.3333333
sample(machines, 5, replace = TRUE)   # simulate the audits for 5 shifts

# ---------------------------------------------------------------------
# R 2.1.2 - Bernoulli case: does one 250 g pack fail the seal check?
# ---------------------------------------------------------------------
# A Bernoulli trial is a binomial with size = 1
dbinom(1, size = 1, prob = 0.05) # P(X = 1), pack fails    -> 0.05
dbinom(0, size = 1, prob = 0.05) # P(X = 0), pack passes   -> 0.95
0.05 * (1 - 0.05)                # variance p(1 - p)       -> 0.0475
rbinom(10, size = 1, prob = 0.05)     # simulate 10 packs (1 = fail)

# ---------------------------------------------------------------------
# R 2.1.3 - The Bernoulli distribution (concept slide)
# ---------------------------------------------------------------------
dbinom(1, size = 1, prob = 0.05) # -> 0.05
dbinom(0, size = 1, prob = 0.05) # -> 0.95

# ---------------------------------------------------------------------
# R 2.1.4 - Binomial case: failed packs in a sample of 20
# ---------------------------------------------------------------------
dbinom(1, size = 20, prob = 0.05)      # P(X = 1)          -> 0.3773536
1 - pbinom(2, size = 20, prob = 0.05)  # P(X >= 3), stop the line -> 0.07548367
20 * 0.05                              # expected failed packs -> 1

# ---------------------------------------------------------------------
# R 2.1.5 - The Binomial distribution: 2 heads in 10 coin tosses
# ---------------------------------------------------------------------
dbinom(x = 2, size = 10, prob = 0.5)   # -> 0.04394531
round(dbinom(0:10, size = 10, prob = 0.5), 3)
barplot(dbinom(0:10, 10, 0.5), names.arg = 0:10)

# ---------------------------------------------------------------------
# R 2.1.6 - Solving the car factory example (n = 80, p = 0.02)
# ---------------------------------------------------------------------
n <- 80
p <- 0.02
dbinom(2, size = n, prob = p)          # exactly 2         -> 0.2614454
pbinom(1, size = n, prob = p)          # less than 2       -> 0.5229735
1 - pbinom(2, size = n, prob = p)      # more than 2       -> 0.2155811
dbinom(0, size = n, prob = p)          # no defects        -> 0.1986489

# ---------------------------------------------------------------------
# R 2.1.7 - Poisson case: customer complaints per day (lambda = 3)
# ---------------------------------------------------------------------
dpois(0, lambda = 3)                   # P(X = 0)          -> 0.04978707
1 - ppois(5, lambda = 3)               # P(X > 5)          -> 0.08391794
ppois(5, lambda = 3, lower.tail = FALSE)   # same answer

# ---------------------------------------------------------------------
# R 2.1.8 - The Poisson distribution: lambda = 20
# ---------------------------------------------------------------------
dpois(x = 15, lambda = 20)             # P(X = 15)         -> 0.05164885
ppois(15, lambda = 20)                 # P(X <= 15)        -> 0.1565131
barplot(dpois(0:40, lambda = 20), names.arg = 0:40)

# ---------------------------------------------------------------------
# R 2.1.9 - Solving the Zain call center example
# ---------------------------------------------------------------------
lambda <- 1000                         # average calls per hour
capacity <- 1100
1 - ppois(capacity, lambda)            # P(X > 1100)       -> 0.000867641
ppois(capacity, lambda, lower.tail = FALSE)

# ---------------------------------------------------------------------
# R 2.1.10 - Simulation: discrete distributions (1,000 draws)
# ---------------------------------------------------------------------
set.seed(42)                           # same random numbers every run
n <- 1000                              # number of random draws
audit  <- sample(1:6, n, replace = TRUE)
pack   <- rbinom(n, size = 1, prob = 0.05)
failed <- rbinom(n, size = 20, prob = 0.05)
compl  <- rpois(n, lambda = 3)
par(mfrow = c(2, 2))                   # 2 x 2 grid of plots
barplot(table(audit));  barplot(table(pack))
barplot(table(failed)); barplot(table(compl))
par(mfrow = c(1, 1))
mean(failed)                           # close to n*p = 1
mean(compl)                            # close to lambda = 3


# =====================================================================
#  CONTINUOUS DISTRIBUTIONS
# =====================================================================

# ---------------------------------------------------------------------
# R 2.1.11 - Continuous Uniform case: delivery van arrives 8-10 AM
# ---------------------------------------------------------------------
punif(8.5, min = 8, max = 10)          # P(before 8:30)    -> 0.25
1 - punif(9.5, min = 8, max = 10)      # P(after 9:30)     -> 0.25
(8 + 10) / 2                           # average arrival   -> 9 (9:00 AM)
runif(5, min = 8, max = 10)            # simulate 5 days

# ---------------------------------------------------------------------
# R 2.1.12 - Exponential case: customers at a cafe counter (12 per hour)
# ---------------------------------------------------------------------
# rate = 12 per hour = 0.2 per minute
pexp(2, rate = 0.2)                    # P(X <= 2)         -> 0.32968
1 - pexp(10, rate = 0.2)               # P(X > 10)         -> 0.1353353
1 / 0.2                                # mean wait         -> 5

# ---------------------------------------------------------------------
# R 2.1.13 - The Exponential distribution (concept slide)
# ---------------------------------------------------------------------
dexp(2, rate = 0.2)                    # height of the curve at 2
pexp(2, rate = 0.2)                    # area left of 2 = 0.33
rexp(5, rate = 0.2)                    # 5 random waiting times

# ---------------------------------------------------------------------
# R 2.1.14 - Normal case: weight of a "250 g" pack, X ~ N(253, 2)
# ---------------------------------------------------------------------
pnorm(250, mean = 253, sd = 2)         # P(X < 250)        -> 0.0668072
pnorm(255, mean = 253, sd = 2) -
  pnorm(251, mean = 253, sd = 2)       # P(251 < X < 255)  -> 0.6826895
rnorm(5, mean = 253, sd = 2)           # simulate 5 packs

# ---------------------------------------------------------------------
# R 2.1.15 - Z-tables using R: MID exam, mean 70, sd 6
# ---------------------------------------------------------------------
pnorm(75, mean = 70, sd = 6)           # P(X <= 75)        -> 0.7976716
1 - pnorm(75, mean = 70, sd = 6)       # P(X > 75)         -> 0.2023284
pnorm(75, 70, 6, lower.tail = FALSE)   # same answer

# ---------------------------------------------------------------------
# R 2.1.16 - Going backwards: percentiles with qnorm()
# ---------------------------------------------------------------------
qnorm(0.90, mean = 70, sd = 6)         # top 10% cut-off   -> 77.68931
qnorm(0.05, mean = 70, sd = 6)         # bottom 5%         -> 60.13088
qnorm(0.975)                           # Z for 97.5%       -> 1.959964
pnorm(77.68931, mean = 70, sd = 6)     # check             -> 0.9

# ---------------------------------------------------------------------
# R 2.1.17 - Simulation: continuous distributions (1,000 draws)
# ---------------------------------------------------------------------
set.seed(42)
n <- 1000
van    <- runif(n, min = 8, max = 10)
gap    <- rexp(n, rate = 0.2)
weight <- rnorm(n, mean = 253, sd = 2)
par(mfrow = c(2, 2))
hist(van); hist(gap); hist(weight)
hist(weight, freq = FALSE)             # density scale
curve(dnorm(x, 253, 2), add = TRUE)    # theoretical curve
par(mfrow = c(1, 1))
mean(gap)                              # close to 1 / 0.2 = 5
mean(weight < 250)                     # share of packs under 250 g

# ---------------------------------------------------------------------
# R 2.1.18 - How to find the right distribution (package fitdistrplus)
# ---------------------------------------------------------------------
# install.packages("fitdistrplus")     # run once
library(fitdistrplus)
my_data <- rnorm(2000, mean = 25, sd = 8)
descdist(my_data)                      # Cullen-Frey graph
fit_norm  <- fitdist(my_data, "norm")
fit_logis <- fitdist(my_data, "logis")
gofstat(list(fit_norm, fit_logis))     # lower AIC/BIC = better fit
summary(fit_norm)


# =====================================================================
#  EXTRA CHECKS (worked examples on slides that have no R box)
# =====================================================================
# Fair die, X ~ U(1, 6) ("Discrete Uniform - PMF Uses" slide)
1 / 6                                  # P(X = 3)          -> 0.167
sum(1:6 %% 2 == 0) / 6                 # P(even number)    -> 0.5
sum(1:6 >= 2 & 1:6 <= 5) / 6           # P(2 <= X <= 5)    -> 0.667
# Deliveries U(8, 12) ("Continuous Uniform - Business Cases" slide)
punif(9, min = 8, max = 12)            # P(before 9 AM)    -> 0.25
# Empirical rule: share within 1, 2 and 3 standard deviations
pnorm(1) - pnorm(-1)                   # -> 0.6826895
pnorm(2) - pnorm(-2)                   # -> 0.9544997
pnorm(3) - pnorm(-3)                   # -> 0.9973002
# Z-scores (Khalid's exams)
(90 - 70) / 10                         # Python   -> 2
(90 - 80) / 10                         # Database -> 1


# =====================================================================
#  PRACTICE EXERCISE SOLUTIONS (same numbers as the practice slides)
# =====================================================================

# Practice 2.1.1 - Discrete Uniform: pick one of 8 baristas at random
1 / 8                                  # a) P(X = 3)        -> 0.125
sum(1:8 <= 3) / 8                      # b) P(X <= 3)       -> 0.375
mean(1:8); (8^2 - 1) / 12              # c) mean 4.5, variance 5.25

# Practice 2.1.2 - Bernoulli: 10% pay with a mobile wallet
dbinom(1, size = 1, prob = 0.10)       # a) -> 0.1
dbinom(0, size = 1, prob = 0.10)       # b) -> 0.9
0.10 * (1 - 0.10)                      # c) mean 0.1, variance 0.09

# Practice 2.1.3 - Binomial: 12 customers, 30% order a pastry
dbinom(4, size = 12, prob = 0.3)       # a) -> 0.2311397
pbinom(2, size = 12, prob = 0.3)       # b) -> 0.2528153
1 - pbinom(5, size = 12, prob = 0.3)   # c) -> 0.1178487
12 * 0.3                               # d) -> 3.6

# Practice 2.1.4 - Poisson: 6 online orders per hour in the evening
dpois(4, lambda = 6)                   # a) -> 0.1338526
dpois(0, lambda = 6)                   # b) -> 0.002478752
1 - ppois(10, lambda = 6)              # c) -> 0.04262092

# Practice 2.1.5 - Continuous Uniform: roasting time U(12, 16) minutes
punif(13, min = 12, max = 16)          # a) -> 0.25
punif(15, 12, 16) - punif(13.5, 12, 16)   # b) -> 0.375
(12 + 16) / 2                          # c) -> 14 minutes

# Practice 2.1.6 - Exponential: packing machine, one breakdown every 50 days
pexp(10, rate = 1/50)                  # a) -> 0.1812692
1 - pexp(100, rate = 1/50)             # b) -> 0.1353353
1 / (1/50)                             # c) -> 50 days

# Practice 2.1.7 - Normal: cafe daily sales ~ N(2000, 250) JOD
pnorm(1600, mean = 2000, sd = 250)                  # a) -> 0.05479929
pnorm(2300, 2000, 250) - pnorm(1800, 2000, 250)     # b) -> 0.6730749
qnorm(0.95, mean = 2000, sd = 250)                  # c) -> 2411.213
