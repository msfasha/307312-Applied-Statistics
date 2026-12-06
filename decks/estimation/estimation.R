# =====================================================================
# 307312 Applied Statistics for Business
# Part 2.2 - Introduction to Estimation in Statistics
# Companion R script (base R only, no packages needed)
#
# Running case: Ma'roof coffee, a Jordanian coffee roaster and packer.
# All Ma'roof numbers are ILLUSTRATIVE, for teaching only; they are
# not company data.
#
# Each section is numbered R 2.2.1, R 2.2.2, ... and matches the R slide
# with the same number in the deck. Run the script section by
# section (Ctrl + Enter in Positron). Because we use set.seed(), your
# numbers will match the slides.
# =====================================================================


# ---------------------------------------------------------------------
# R 2.2.1 Point estimates
# ---------------------------------------------------------------------
# QC weighs a random sample of 40 "250 g" packs (simulated data)
set.seed(2025)
weights <- round(rnorm(40, mean = 252, sd = 4), 1)
mean(weights)   # x-bar estimates mu
sd(weights)     # s estimates sigma

# Seal check: 3 of 60 sampled packs failed
p_hat <- 3 / 60  # p-hat estimates p
p_hat


# ---------------------------------------------------------------------
# R 2.2.2 Sampling distribution of the mean
# ---------------------------------------------------------------------
# Every hour QC weighs 30 packs and records the mean.
# Repeat for 1,000 hours and look at all the hourly means.
set.seed(1)
hourly_means <- replicate(1000,
  mean(rnorm(30, mean = 252, sd = 4)))
mean(hourly_means)   # close to mu = 252
sd(hourly_means)     # close to the SE
4 / sqrt(30)         # theory: SE = sigma / sqrt(n)
hist(hourly_means, breaks = 30, col = "plum",
     main = "1,000 hourly sample means (n = 30)",
     xlab = "Mean pack weight (g)")


# ---------------------------------------------------------------------
# R 2.2.3 Central Limit Theorem simulation
# ---------------------------------------------------------------------
# Population: minutes between customers at a Ma'roof cafe counter.
# Exponential with mean 2 minutes: right-skewed, NOT normal.
set.seed(42)
clt_means <- function(n) {
  replicate(10000, mean(rexp(n, rate = 1/2)))
}
par(mfrow = c(2, 2))
for (n in c(1, 5, 30, 100)) {
  hist(clt_means(n), breaks = 40, freq = FALSE,
       main = paste("n =", n), xlab = "Sample mean (minutes)")
  curve(dnorm(x, 2, 2 / sqrt(n)), add = TRUE, lwd = 2)
}
par(mfrow = c(1, 1))
m30 <- clt_means(30)
mean(m30)   # about 2      (mean of the means = mu)
sd(m30)     # about 0.365  (SE = sigma / sqrt(n) = 2 / sqrt(30))


# ---------------------------------------------------------------------
# R 2.2.4 Empirical proof: s / sqrt(n) estimates the true SD of the means
# ---------------------------------------------------------------------
set.seed(7)
population <- rnorm(1e6, mean = 252, sd = 4)   # one million packs
sample_size <- 30; num_samples <- 1000
sample_means <- numeric(num_samples)
sample_sds <- numeric(num_samples)
for (i in 1:num_samples) {
  s <- sample(population, sample_size)
  sample_means[i] <- mean(s)
  sample_sds[i] <- sd(s)
}
sd(sample_means)                       # true SD of sample means
mean(sample_sds / sqrt(sample_size))   # average estimated SE
hist(sample_means, breaks = 30, col = "plum")


# ---------------------------------------------------------------------
# R 2.2.5 What does "95% confidence" mean? 100 intervals
# ---------------------------------------------------------------------
set.seed(10)
mu <- 252; sigma <- 4; n <- 36
z <- qnorm(0.975)
lower <- upper <- numeric(100)
for (i in 1:100) {
  xbar <- mean(rnorm(n, mu, sigma))
  lower[i] <- xbar - z * sigma / sqrt(n)
  upper[i] <- xbar + z * sigma / sqrt(n)
}
hit <- lower <= mu & mu <= upper
sum(hit)   # intervals that contain mu
plot(NA, xlim = range(lower, upper), ylim = c(1, 100),
     xlab = "Pack weight (g)", ylab = "Sample")
segments(lower, 1:100, upper, 1:100,
         col = ifelse(hit, "grey", "red"))
abline(v = mu, col = "darkgreen", lwd = 2)


# ---------------------------------------------------------------------
# R 2.2.6 Confidence interval with Z
# ---------------------------------------------------------------------
# Lecture example: student weights, n = 50, mean = 73.16, sigma = 8.63
n <- 50; xbar <- 73.16; sigma <- 8.63
z <- qnorm(0.95)   # 90% CI: 5% in each tail
z
# margin of error
me <- z * sigma / sqrt(n)
me
c(xbar - me, xbar + me)


# ---------------------------------------------------------------------
# R 2.2.7 Ma'roof: 95% CI with Z
# ---------------------------------------------------------------------
n <- 36; xbar <- 252.1; sigma <- 4
z <- qnorm(0.975)   # 95% CI
z
se <- sigma / sqrt(n)
me <- z * se        # margin of error
me
round(c(xbar - me, xbar + me), 2)


# ---------------------------------------------------------------------
# R 2.2.8 Confidence interval with t
# ---------------------------------------------------------------------
# Lecture example: n = 20, mean = 72.94, s = 8.3946, 90% CI
n <- 20; xbar <- 72.94; s <- 8.3946
t_val <- qt(0.95, df = n - 1)   # 90% CI
t_val
me <- t_val * s / sqrt(n)
me
c(xbar - me, xbar + me)

# z vs t for a 95% CI
qnorm(0.975)
qt(0.975, df = c(5, 30, 100))


# ---------------------------------------------------------------------
# R 2.2.9 Ma'roof: 95% CI with t
# ---------------------------------------------------------------------
# New 500 g cardamom line: 12 packs weighed (raw data)
cardamom <- c(498.2, 501.5, 497.9, 499.4,
              502.1, 496.8, 500.3, 498.7,
              499.9, 497.5, 501.0, 498.4)
mean(cardamom)
sd(cardamom)
t.test(cardamom, conf.level = 0.95)$conf.int


# ---------------------------------------------------------------------
# R 2.2.10 Practice answers
# ---------------------------------------------------------------------
# 16 packs of 1 kg Turkish coffee: mean = 998.6 g, s = 6.4 g
n <- 16; xbar <- 998.6; s <- 6.4
# b) 95% CI with t (sigma unknown, df = 15)
me_t <- qt(0.975, df = n - 1) * s / sqrt(n)
round(c(xbar - me_t, xbar + me_t), 2)
# c) 99% CI with t
me_99 <- qt(0.995, df = n - 1) * s / sqrt(n)
round(c(xbar - me_99, xbar + me_99), 2)
# d) If sigma = 6.4 g were known: 95% CI with z
me_z <- qnorm(0.975) * s / sqrt(n)
round(c(xbar - me_z, xbar + me_z), 2)


# ---------------------------------------------------------------------
# R 2.2.11 Needed sample size
# ---------------------------------------------------------------------
z <- qnorm(0.975); sigma <- 4; E <- 1
(z * sigma / E)^2
ceiling((z * sigma / E)^2)   # always round UP
# Halve the margin of error (E = 0.5)
ceiling((z * sigma / 0.5)^2)
