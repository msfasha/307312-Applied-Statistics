# =====================================================================
#  Part 3 - Introduction to Inferential Statistics
#  Companion R script: the R version of every Excel example.
#
#  The numbers match the slides: "R3.05" here is the code box labelled
#  "R3.05" in the deck, placed right after the matching Excel slide.
#
#  Data: students.xlsx from the Practical 2 ZIP (only needed for R3.02).
#  Only base R is needed, plus readxl for R3.02:
#  install.packages("readxl")   # run once
#
#  How to use: open in RStudio and run line by line
#  (Ctrl + Enter on Windows, Cmd + Enter on Mac).
#  Set the working folder to the folder that holds students.xlsx:
#  Session > Set Working Directory > To Source File Location.
# =====================================================================

# Load the students data (used in R3.02)
library(readxl)
students <- as.data.frame(read_excel("students.xlsx", sheet = "students",
                                     na = "NA"))


# ---------------------------------------------------------------------
# R3.00 - Simulation: means of a skewed population are approximately normal
#         (slide "Empirical Proof that Standard Error is an Approximate...")
# ---------------------------------------------------------------------
set.seed(1)
# Start with a strongly right-skewed exponential population
population <- rexp(1000000, rate = 1 / 50)
true_sigma <- 50 # Theoretical SD of an exponential distribution with mean 50

# Simulation setup
sample_size <- 30
num_samples <- 1000
sample_means <- numeric(num_samples)
sample_sds <- numeric(num_samples)
for (i in 1:num_samples) {
  s <- sample(population, sample_size)
  sample_means[i] <- mean(s)
  sample_sds[i] <- sd(s)
}
# Compare the observed SD of the sample means with the theoretical SE
sd_of_sample_means <- sd(sample_means)
average_se <- mean(sample_sds / sqrt(sample_size))
theoretical_se <- true_sigma / sqrt(sample_size)
cat("Observed SD of sample means:", round(sd_of_sample_means, 4), "\n")
cat("Theoretical SE:", round(theoretical_se, 4), "\n")
cat("Average estimated SE:", round(average_se, 4), "\n")

# The population is skewed, while the sample means are approximately normal
par(mfrow = c(1, 2))
hist(population, breaks = 50, probability = TRUE, col = "gray80",
     main = "Population (Exponential)",
     xlab = "Value", ylab = "Density")
hist(sample_means, breaks = 30, probability = TRUE, col = "steelblue",
     main = paste("Sample Means (n =", sample_size, ")"),
     xlab = "Sample Mean", ylab = "Density")
curve(dnorm(x, mean = mean(population), sd = theoretical_se),
      add = TRUE, col = "red", lwd = 2)
legend("topright", legend = "Normal approximation", col = "red",
       lwd = 2, bty = "n")
par(mfrow = c(1, 1))


# ---------------------------------------------------------------------
# R3.01 - Confidence Interval Using Z
# ---------------------------------------------------------------------
n <- 50;  xbar <- 73.16;  sigma <- 8.63

# 90% confidence: 5% in each tail
z <- qnorm(0.95)
z
#> [1] 1.644854

# Margin of error, same as =CONFIDENCE.NORM(0.1, 8.63, 50)
margin <- z * sigma / sqrt(n)
margin
#> [1] 2.007488

# The 90% confidence interval
c(lower = xbar - margin, upper = xbar + margin)
#>    lower    upper 
#> 71.15251 75.16749 

# ---------------------------------------------------------------------
# R3.02 - Confidence Interval Using T
# ---------------------------------------------------------------------
n <- 20;  xbar <- 72.94;  s <- 8.3946

# t value for 90% confidence with df = n - 1
t <- qt(0.95, df = n - 1)
t
#> [1] 1.729133

# Margin of error, same as =CONFIDENCE.T(0.1, 8.3946, 20)
margin <- t * s / sqrt(n)
margin
#> [1] 3.245737
c(lower = xbar - margin, upper = xbar + margin)
#>    lower    upper 
#> 69.69426 76.18574 

# With the raw data, t.test() does all of this in one line
set.seed(1)                          # same sample every run
w <- sample(students$weight, 20)     # 20 random weights
t.test(w, conf.level = 0.90)$conf.int[1:2]
#> [1] 70.33185 77.14815

# ---------------------------------------------------------------------
# R3.03 - One Sample T-Test (Two Tails)
# ---------------------------------------------------------------------
delivery <- c(1, 3, 5, 3, 3, 4, 2, 5, 3, 6,
              4, 3, 1, 4, 2, 2, 3, 4, 5, 2,
              1, 4, 6, 4, 4, 1, 3, 6, 2, 4,
              4, 2, 3, 3, 4, 3, 3, 5, 4, 5)

# H0: mu = 3   vs   Ha: mu != 3   (two tails)
t.test(delivery, mu = 3)
#
#> 	One Sample t-test
#
#> data:  delivery
#> t = 1.8415, df = 39, p-value = 0.07316
#> alternative hypothesis: true mean is not equal to 3
#> 95 percent confidence interval:
#>  2.960655 3.839345
#> sample estimates:
#> mean of x 
#>       3.4 
#

# Critical value for alpha = 0.05, two tails, df = 39
qt(0.975, df = 39)
#> [1] 2.022691

# ---------------------------------------------------------------------
# R3.04 - One Sample T-Test (Upper Tail)
# ---------------------------------------------------------------------
output <- c(517, 528, 517, 494, 537, 486, 515, 528, 500, 564,
            521, 510, 512, 519, 518, 534, 483, 520, 539, 530,
            509, 547, 526, 538, 531, 509, 538, 491, 505, 534)

# H0: mu <= 500   vs   H1: mu > 500   (upper tail)
# No dummy column needed: tell R the direction
t.test(output, mu = 500, alternative = "greater")
#
#> 	One Sample t-test
#
#> data:  output
#> t = 5.9403, df = 29, p-value = 9.383e-07
#> alternative hypothesis: true mean is greater than 500
#> 95 percent confidence interval:
#>  514.2793      Inf
#> sample estimates:
#> mean of x 
#>       520 
#

# Critical value for alpha = 0.05, one tail, df = 29
qt(0.95, df = 29)
#> [1] 1.699127

# ---------------------------------------------------------------------
# R3.05 - Paired T-Test
# ---------------------------------------------------------------------
score1 <- c(67, 62, 60, 53, 75, 64, 43, 74, 59, 54,
            66, 81, 55, 64, 72, 76, 75, 90, 83, 64,
            49, 41, 75, 66, 75, 49, 91, 68, 72, 87)
score2 <- c(71, 64, 57, 52, 77, 79, 48, 70, 53, 58,
            66, 90, 57, 68, 71, 78, 73, 92, 90, 73,
            51, 51, 87, 66, 74, 57, 89, 69, 72, 93)

# Paired test: H1: score2 is higher than score1
t.test(score2, score1, paired = TRUE,
       alternative = "greater")
#
#> 	Paired t-test
#
#> data:  score2 and score1
#> t = 3.188, df = 29, p-value = 0.001711
#> alternative hypothesis: true mean difference is greater than 0
#> 95 percent confidence interval:
#>  1.338791      Inf
#> sample estimates:
#> mean difference 
#>        2.866667 
#

# ---------------------------------------------------------------------
# R3.06 - Two Sample T-Test (Equal Variances)
# ---------------------------------------------------------------------
male <- c(39647.68, 55726.10, 34717.77, 29999.35,
          50763.66, 52433.73, 44385.84, 36599.27,
          47842.44, 30854.42, 58614.72, 62887.03,
          48288.53, 43191.15, 43756.58, 48453.00,
          23090.67, 55660.20, 57527.17, 65776.23,
          50011.69, 46213.64, 42211.41, 61384.55,
          49780.18, 50474.57, 43281.92, 55484.64,
          24409.73, 40489.49)
female <- c(29543.60, 30972.76, 33216.12, 24143.27,
            40466.69, 29543.60, 47760.48, 45054.95,
            42742.79, 42202.39, 40606.41, 29783.76,
            46945.17, 29555.94, 45042.30, 29555.94,
            45625.09, 28017.87, 35840.90, 33648.38,
            46858.67, 42463.48, 33200.27, 28338.17,
            26265.35, 34373.99, 37312.85, 37709.73,
            35106.01, 37807.11)

# Two tails, variances assumed EQUAL (pooled t-test)
t.test(male, female, var.equal = TRUE)
#
#> 	Two Sample t-test
#
#> data:  male and female
#> t = 4.3077, df = 58, p-value = 6.453e-05
#> alternative hypothesis: true difference in means is not equal to 0
#> 95 percent confidence interval:
#>   5429.062 14854.493
#> sample estimates:
#> mean of x mean of y 
#>  46465.25  36323.47 
#

# ---------------------------------------------------------------------
# R3.07 - Two Sample T-Test (Unequal Variances)
# ---------------------------------------------------------------------
pol <- c(30796.16, 32038.41, 32038.41, 32996.39,
         33648.38, 41430.16, 40032.78, 39710.80,
         36911.26, 45900.13, 35270.19, 43318.41,
         41282.13, 41430.16, 21485.62, 29195.50,
         45141.81, 34492.08, 27893.26, 38591.54,
         33726.58, 29832.22, 32154.94, 34686.49,
         25607.82, 33726.58, 37782.86, 35507.83,
         33955.21, 25883.03)
soc <- c(33641.73, 29635.67, 38738.01, 21453.99,
         31484.80, 34287.96, 35583.43, 28672.85,
         30062.71, 34420.48, 33641.73, 26291.32,
         31151.42, 38738.01, 33565.74, 31484.80,
         32194.59, 35746.22, 28281.25, 31405.48,
         32194.59, 35987.41, 35583.43, 34227.49,
         25758.88, 34373.99, 25658.83, 34201.58,
         31151.42, 33641.73)

# H1: political science mean is higher (upper tail)
# alpha = 1%; unequal variances = Welch (R's default)
t.test(pol, soc, alternative = "greater",
       conf.level = 0.99)
#
#> 	Welch Two Sample t-test
#
#> data:  pol and soc
#> t = 2.1512, df = 50.421, p-value = 0.01814
#> alternative hypothesis: true difference in means is greater than 0
#> 99 percent confidence interval:
#>  -324.1923       Inf
#> sample estimates:
#> mean of x mean of y 
#>  34882.24  32108.72 
#

# ---------------------------------------------------------------------
# R3.08 - One-Sample Proportion Test
# ---------------------------------------------------------------------
x <- 140;  n <- 200;  p0 <- 0.75

p_hat <- x / n
p_hat
#> [1] 0.7

# Test statistic z
z <- (p_hat - p0) / sqrt(p0 * (1 - p0) / n)
z
#> [1] -1.632993

# Two-tailed p-value
2 * pnorm(-abs(z))
#> [1] 0.1024704

# Built-in test (correct = FALSE gives the same z-test;
# R reports X-squared, which is z squared)
prop.test(x, n, p = p0, correct = FALSE)$p.value
#> [1] 0.1024704

# ---------------------------------------------------------------------
# R3.09 - Two-Sample Proportion Test
# ---------------------------------------------------------------------
x1 <- 65;  n1 <- 100     # new treatment
x2 <- 50;  n2 <- 100     # standard treatment

p1 <- x1 / n1;  p2 <- x2 / n2
p  <- (x1 + x2) / (n1 + n2)      # pooled proportion
p
#> [1] 0.575

z <- (p1 - p2) / sqrt(p * (1 - p) * (1 / n1 + 1 / n2))
z
#> [1] 2.145596

# One-tailed p-value: H1: p1 > p2
1 - pnorm(z)
#> [1] 0.01595263

# Built-in test gives the same p-value
prop.test(c(x1, x2), c(n1, n2), alternative = "greater",
          correct = FALSE)$p.value
#> [1] 0.01595263

# ---------------------------------------------------------------------
# R3.10 - Chi-Square Test of Independence
# ---------------------------------------------------------------------
# The observed frequency table
observed <- matrix(c(30, 40,
                     50, 30,
                     20, 30), nrow = 3, byrow = TRUE,
                   dimnames = list(c("Under 30", "30 to 50",
                                     "Over 50"),
                                   c("Product A", "Product B")))

result <- chisq.test(observed)
result
#
#> 	Pearson's Chi-squared test
#
#> data:  observed
#> X-squared = 8.4286, df = 2, p-value = 0.01478
#

result$expected            # expected frequencies
#>          Product A Product B
#> Under 30        35        35
#> 30 to 50        40        40
#> Over 50         25        25

qchisq(0.95, df = 2)       # critical value, alpha = 0.05
#> [1] 5.991465

# ---------------------------------------------------------------------
# R3.11 - One-Way ANOVA
# ---------------------------------------------------------------------
scores <- data.frame(
  group = rep(c("A", "B", "C"), each = 5),
  score = c(82, 88, 84, 90, 85,
            78, 75, 80, 82, 77,
            90, 92, 95, 91, 94))

tapply(scores$score, scores$group, mean)   # group means
#>    A    B    C 
#> 85.8 78.4 92.4 

# One-way ANOVA (like Anova: Single Factor)
model <- aov(score ~ group, data = scores)
summary(model)
#>             Df Sum Sq Mean Sq F value   Pr(>F)    
#> group        2  490.5  245.27   33.75 1.18e-05 ***
#> Residuals   12   87.2    7.27                     
#> ---
#> Signif. codes:  0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1

# Post hoc test: which groups differ?
TukeyHSD(model)
#>   Tukey multiple comparisons of means
#>     95% family-wise confidence level
#
#> Fit: aov(formula = score ~ group, data = scores)
#
#> $group
#>     diff        lwr       upr     p adj
#> B-A -7.4 -11.948427 -2.851573 0.0025537
#> C-A  6.6   2.051573 11.148427 0.0058211
#> C-B 14.0   9.451573 18.548427 0.0000080
#

# ---------------------------------------------------------------------
# R3.12 - Simple Linear Regression
# ---------------------------------------------------------------------
houses <- data.frame(
  price = c(250, 315, 270, 230, 450,
            190, 350, 300, 280, 310),
  size  = c(1500, 1800, 1650, 1400, 2000,
            1300, 1850, 1600, 1500, 1700))

model <- lm(price ~ size, data = houses)
summary(model)
#
#> Call:
#> lm(formula = price ~ size, data = houses)
#
#> Residuals:
#>     Min      1Q  Median      3Q     Max 
#> -32.891 -11.816  -2.266  13.125  39.297 
#
#> Coefficients:
#>               Estimate Std. Error t value Pr(>|t|)    
#> (Intercept) -217.42188   62.32294  -3.489  0.00821 ** 
#> size           0.31406    0.03794   8.278 3.41e-05 ***
#> ---
#> Signif. codes:  0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
#
#> Residual standard error: 24.47 on 8 degrees of freedom
#> Multiple R-squared:  0.8955,	Adjusted R-squared:  0.8824 
#> F-statistic: 68.53 on 1 and 8 DF,  p-value: 3.412e-05
#

confint(model)     # Lower 95% and Upper 95%
#>                    2.5 %      97.5 %
#> (Intercept) -361.1388328 -73.7049172
#> size           0.2265748   0.4015502

# ---------------------------------------------------------------------
# R3.13 - Multiple Linear Regression
# ---------------------------------------------------------------------
houses <- data.frame(
  price    = c(250, 315, 270, 230, 450,
               190, 350, 300, 280, 310),
  size     = c(1500, 1800, 1650, 1400, 2000,
               1300, 1850, 1600, 1500, 1700),
  bedrooms = c(3, 4, 3, 2, 4, 3, 4, 3, 3, 3),
  age      = c(10, 15, 5, 20, 2, 30, 8, 12, 10, 6),
  location = c(2, 3, 3, 2, 3, 1, 3, 2, 2, 3))

model <- lm(price ~ size + bedrooms + age + location,
            data = houses)
summary(model)
#
#> Call:
#> lm(formula = price ~ size + bedrooms + age + location, data = houses)
#
#> Residuals:
#>        1        2        3        4        5        6 
#>  -9.5672   1.2542  -9.1493   4.3745   4.8965  -0.8803 
#>        7        8        9       10 
#>  -1.7763 -13.4796  20.4328   3.8945 
#
#> Coefficients:
#>               Estimate Std. Error t value Pr(>|t|)    
#> (Intercept) -322.33681   73.17067  -4.405 0.006987 ** 
#> size           0.56681    0.07555   7.502 0.000665 ***
#> bedrooms     -36.58216   14.88472  -2.458 0.057391 .  
#> age           -1.38428    0.96426  -1.436 0.210597    
#> location     -72.36079   15.29873  -4.730 0.005197 ** 
#> ---
#> Signif. codes:  0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
#
#> Residual standard error: 12.95 on 5 degrees of freedom
#> Multiple R-squared:  0.9817,	Adjusted R-squared:  0.9671 
#> F-statistic: 67.08 on 4 and 5 DF,  p-value: 0.0001563
#

# ---------------------------------------------------------------------
# R3.14 - Checking the Regression Assumptions
# ---------------------------------------------------------------------
# houses: the data frame from R3.12
model <- lm(price ~ size, data = houses)
res <- residuals(model)          # actual - predicted

par(mfrow = c(1, 2))
# Linearity and equal spread
plot(fitted(model), res, pch = 19, col = "steelblue",
     main = "Residuals vs Fitted",
     xlab = "Predicted price", ylab = "Residual")
abline(h = 0, lty = 2)

# Normality of errors: Q-Q plot
qqnorm(res, pch = 19, col = "steelblue")
qqline(res, col = "red")
par(mfrow = c(1, 1))

# Formal normality test (p > 0.05: looks normal)
shapiro.test(res)$p.value
#> [1] 0.8929059
