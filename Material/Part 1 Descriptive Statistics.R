# =====================================================================
#  Part 1 - Descriptive Statistics
#  Companion R script: the R version of every Excel example.
#
#  The numbers match the slides: "R1.05" here is the code box labelled
#  "R1.05" in the deck, placed right after the matching Excel slide.
#
#  Data: students.xlsx from the Practical 1 ZIP (same folder as this script).
#  Only base R is needed, plus the readxl package to read Excel files:
#  install.packages("readxl")   # run once
#
#  How to use: open in RStudio and run line by line
#  (Ctrl + Enter on Windows, Cmd + Enter on Mac).
#  Set the working folder to the folder that holds students.xlsx:
#  Session > Set Working Directory > To Source File Location.
# =====================================================================


# ---------------------------------------------------------------------
# R1.01 - Loading the Students Dataset
# ---------------------------------------------------------------------
# Install the package once: install.packages("readxl")
library(readxl)

# Read the "students" sheet (empty cells are written as NA)
students <- read_excel("students.xlsx", sheet = "students",
                       na = "NA")
students <- as.data.frame(students)

nrow(students)     # number of rows (students)
#> [1] 8239
ncol(students)     # number of columns (variables)
#> [1] 17
names(students)[1:8]
#> [1] "#"       "stud.id" "name"    "gender"  "age"    
#> [6] "height"  "weight"  "country"
head(students[, c("gender", "age", "height", "country")], 3)
#>   gender age height country
#> 1 Female  19    160  Turkey
#> 2 Female  19    172   Other
#> 3 Female  22    168      UK

# ---------------------------------------------------------------------
# R1.02 - Frequency Distribution Table
# ---------------------------------------------------------------------
# Absolute frequency: students per country
freq <- sort(table(students$country),
             decreasing = TRUE)
freq
#
#>  Italy  Other     UK  Russa Turkey 
#>   2797   2688   1839    585    330 

# Relative (%) and cumulative (%) frequency
rel <- prop.table(freq) * 100
round(rel, 2)
#
#>  Italy  Other     UK  Russa Turkey 
#>  33.95  32.63  22.32   7.10   4.01 
round(cumsum(rel), 2)
#>  Italy  Other     UK  Russa Turkey 
#>  33.95  66.57  88.89  95.99 100.00 

# Put the three columns together in one table
data.frame(Students   = as.vector(freq),
           Relative   = round(as.vector(rel), 2),
           Cumulative = round(cumsum(as.vector(rel)),
                              2),
           row.names  = names(freq))
#>        Students Relative Cumulative
#> Italy      2797    33.95      33.95
#> Other      2688    32.63      66.57
#> UK         1839    22.32      88.89
#> Russa       585     7.10      95.99
#> Turkey      330     4.01     100.00

# ---------------------------------------------------------------------
# R1.03 - Converting Numerical Values into Categories
# ---------------------------------------------------------------------
# Age into age groups with cut()
age_group <- cut(students$age,
                 breaks = c(-Inf, 19, 29, 39, 49, 59, Inf),
                 labels = c("<20", "20-29", "30-39",
                            "40-49", "50-59", "60-70"))
table(age_group)
#> age_group
#>   <20 20-29 30-39 40-49 50-59 60-70 
#>  1246  6600   110   123   109    51 

# Average of the two exam scores into letter grades
avg <- (students$score1 + students$score2) / 2
grade <- cut(avg, breaks = c(0, 50, 60, 70, 80, 100),
             labels = c("F", "D", "C", "B", "A"),
             right = FALSE)      # [50, 60) means >= 50 and < 60
table(grade, useNA = "ifany")    # NA = no exam scores
#> grade
#>    F    D    C    B    A <NA> 
#>  587  767  931 1575 1032 3347 

# ---------------------------------------------------------------------
# R1.04 - Cross-tabulation (Contingency Table)
# ---------------------------------------------------------------------
# Count of students: major (rows) by gender (columns)
tab <- table(students$major, students$gender)

# addmargins() adds the totals, like Excel's Grand Total
addmargins(tab)
#>                             
#>                              Female Male  Sum
#>   Biology                       959  638 1597
#>   Economics and Finance         461  863 1324
#>   Environmental Sciences        745  881 1626
#>   Mathematics and Statistics    276  949 1225
#>   Political Science             978  477 1455
#>   Social Sciences               691  321 1012
#>   Sum                          4110 4129 8239

# Row percentages: share of each gender within a major
round(prop.table(tab, margin = 1) * 100, 1)
#>                             
#>                              Female Male
#>   Biology                      60.1 39.9
#>   Economics and Finance        34.8 65.2
#>   Environmental Sciences       45.8 54.2
#>   Mathematics and Statistics   22.5 77.5
#>   Political Science            67.2 32.8
#>   Social Sciences              68.3 31.7

# ---------------------------------------------------------------------
# R1.05 - Bar Chart
# ---------------------------------------------------------------------
# Step 1: the frequency table
counts <- table(students$country)
counts
#
#>  Italy  Other  Russa Turkey     UK 
#>   2797   2688    585    330   1839 

# Step 2: the bar chart
barplot(counts,
        main = "Number of Students by Country",
        ylab = "Number of students",
        col  = "steelblue")

# ---------------------------------------------------------------------
# R1.06 - Pie Chart
# ---------------------------------------------------------------------
counts <- table(students$country)

# Percentage of each country, used in the labels
pct    <- round(prop.table(counts) * 100, 1)
labels <- paste0(names(counts), ", ", pct, "%")
labels
#> [1] "Italy, 33.9%" "Other, 32.6%" "Russa, 7.1%" 
#> [4] "Turkey, 4%"   "UK, 22.3%"   

pie(counts,
    labels = labels,
    main   = "Students Percentage by Country",
    col    = c("steelblue", "darkorange", "gray70",
               "gold", "purple"))

# ---------------------------------------------------------------------
# R1.07 - Pareto Chart
# ---------------------------------------------------------------------
# Sort the counts from largest to smallest
counts  <- sort(table(students$country), decreasing = TRUE)
cum_pct <- cumsum(counts) / sum(counts) * 100
round(cum_pct, 1)
#>  Italy  Other     UK  Russa Turkey 
#>   33.9   66.6   88.9   96.0  100.0 

# Bars: the counts. y axis goes up to the total.
bp <- barplot(counts, col = "steelblue",
              ylim = c(0, sum(counts) * 1.05),
              main = "Pareto Chart: Students by Country")

# Line: cumulative %, on the same scale as the bars
lines(bp, cum_pct / 100 * sum(counts),
      type = "b", pch = 19, col = "darkorange")
# Right axis for the percentages
axis(4, at = seq(0, 1, 0.25) * sum(counts),
     labels = paste0(seq(0, 100, 25), "%"))

# ---------------------------------------------------------------------
# R1.08 - Side by Side Bar Chart
# ---------------------------------------------------------------------
# Two-way table: gender (rows) by major (columns)
tab <- table(students$gender, students$major)

# Short names so the labels fit under the bars
colnames(tab) <- c("Biology", "Econ & Fin", "Env Sci",
                   "Math & Stat", "Pol Sci", "Soc Sci")

barplot(tab,
        beside = TRUE,        # side by side
        col    = c("darkorange", "steelblue"),
        legend.text = TRUE,   # add a legend
        main   = "Distribution of Major by Gender",
        ylab   = "Number of students")

# ---------------------------------------------------------------------
# R1.09 - Histograms
# ---------------------------------------------------------------------
par(mfrow = c(1, 2))     # two charts side by side

hist(students$age,
     main = "Students Distribution by Age",
     xlab = "Age", col = "steelblue")

hist(students$height,
     main = "Students Distribution by Height",
     xlab = "Height (cm)", col = "steelblue",
     breaks = 30)        # more bins = more detail

par(mfrow = c(1, 1))     # back to one chart per page

# ---------------------------------------------------------------------
# R1.10 - Scatter Plot
# ---------------------------------------------------------------------
# Keep only Turkish female students
tf <- subset(students,
             country == "Turkey" & gender == "Female")
nrow(tf)
#> [1] 176

plot(tf$height, tf$weight,
     main = "Height vs Weight (Turkish females)",
     xlab = "Height (cm)", ylab = "Weight (kg)",
     pch = 19, col = "steelblue")

# Optional: add a straight trend line
abline(lm(weight ~ height, data = tf), col = "red")

# ---------------------------------------------------------------------
# R1.11 - Functions for Measuring Central Location
# ---------------------------------------------------------------------
x <- c(1, 2, 3, 3, 3, 1, 100)   # the $ data from the Mean slide

mean(x)      # =AVERAGE(array)
#> [1] 16.14286
median(x)    # =MEDIAN(array)
#> [1] 3
min(x)       # =MIN(array)
#> [1] 1
max(x)       # =MAX(array)
#> [1] 100

# R has no built-in mode function:
# count each value, then keep the most frequent one(s)
counts <- table(x)
counts
#> x
#>   1   2   3 100 
#>   2   1   3   1 
names(counts)[counts == max(counts)]   # =MODE(array)
#> [1] "3"

# ---------------------------------------------------------------------
# R1.12 - Practical Exercise Solution (Central Location)
# ---------------------------------------------------------------------
# Filter the rows (like Excel's table filter)
italy <- subset(students, country == "Italy")
# Note: Russia is spelled "Russa" in the data
russa <- subset(students, country == "Russa")

mean(italy$age);  median(italy$age)
#> [1] 22.42581
#> [1] 21
mean(russa$age);  median(russa$age)
#> [1] 22.55214
#> [1] 21

# The mean age of every country in one line
round(tapply(students$age, students$country, mean), 2)
#>  Italy  Other  Russa Turkey     UK 
#>  22.43  22.65  22.55  22.33  22.59 

# Mode of age for the UK
uk_counts <- table(students$age[students$country == "UK"])
names(uk_counts)[which.max(uk_counts)]
#> [1] "20"

# ---------------------------------------------------------------------
# R1.13 - Functions for Measuring Dispersion
# ---------------------------------------------------------------------
x <- c(1, 2, 3, 3, 3, 1, 100)
n <- length(x)

max(x) - min(x)              # Range           =MAX()-MIN()
#> [1] 99
mean(abs(x - mean(x)))       # Mean Abs. Dev.  =AVEDEV()
#> [1] 23.95918
var(x)                       # sample var.     =VAR.S()
#> [1] 1368.143
sd(x)                        # sample st. dev. =STDEV.S()
#> [1] 36.98842

# R has no population versions: rescale by (n - 1) / n
var(x) * (n - 1) / n         # pop. variance   =VAR.P()
#> [1] 1172.694
sqrt(var(x) * (n - 1) / n)   # pop. st. dev.   =STDEV.P()
#> [1] 34.24462

# Careful: R's mad() is the MEDIAN absolute deviation,
# not the same as Excel's AVEDEV

# ---------------------------------------------------------------------
# R1.14 - Practical Exercise Solution (Dispersion)
# ---------------------------------------------------------------------
age <- students$age

max(age) - min(age)            # Range
#> [1] 46
mean(abs(age - mean(age)))     # MAD (AVEDEV)
#> [1] 2.902923
var(age)                       # sample variance
#> [1] 36.78557
sd(age)                        # sample standard deviation
#> [1] 6.065111

# Same measures for each country (filtering in one line)
round(tapply(age, students$country, sd), 3)
#>  Italy  Other  Russa Turkey     UK 
#>  5.670  6.392  5.980  5.450  6.285 

# ---------------------------------------------------------------------
# R1.15 - Descriptive Statistics Summary
# ---------------------------------------------------------------------
age <- students$age
summary(age)   # five-number summary + mean
#>    Min. 1st Qu.  Median    Mean 3rd Qu.    Max. 
#>   18.00   20.00   21.00   22.54   23.00   64.00 

# Like Excel's Descriptive Statistics output
counts <- table(age)
stats <- c(Mean     = mean(age),
           StdError = sd(age) / sqrt(length(age)),
           Median   = median(age),
           Mode     = as.numeric(names(
                        which.max(counts))),
           StdDev   = sd(age),
           Variance = var(age),
           Range    = max(age) - min(age),
           Minimum  = min(age),
           Maximum  = max(age),
           Sum      = sum(age),
           Count    = length(age))
cbind(Value = round(stats, 3))
#>               Value
#> Mean         22.542
#> StdError      0.067
#> Median       21.000
#> Mode         21.000
#> StdDev        6.065
#> Variance     36.786
#> Range        46.000
#> Minimum      18.000
#> Maximum      64.000
#> Sum      185720.000
#> Count      8239.000

# ---------------------------------------------------------------------
# R1.16 - The Coefficient of Variation
# ---------------------------------------------------------------------
ds1 <- c(10, 20, 30, 40, 50)
ds2 <- c(1010, 1020, 1030, 1040, 1050)

sd(ds1);  sd(ds2)         # the same standard deviation
#> [1] 15.81139
#> [1] 15.81139

# Coefficient of variation = standard deviation / mean
sd(ds1) / mean(ds1)       # CV of DS1
#> [1] 0.5270463
sd(ds2) / mean(ds2)       # CV of DS2
#> [1] 0.01535086

# Finance example: risk per unit of return
111.06 / 2980             # stock A
#> [1] 0.03726846
1.3 / 9.8                 # stock B
#> [1] 0.1326531

# ---------------------------------------------------------------------
# R1.17 - Covariance and Correlation
# ---------------------------------------------------------------------
# Heights and weights
cov(students$height, students$weight)   # =COVARIANCE.S()
#> [1] 89.89815
cor(students$height, students$weight)   # =CORREL()
#> [1] 0.9398042

# Heights and ages
cov(students$height, students$age)
#> [1] -0.8861261
cor(students$height, students$age)
#> [1] -0.01318906

# Note: cov() is the SAMPLE covariance (divides by n - 1).
# Excel's COVARIANCE.P divides by n.

# ---------------------------------------------------------------------
# R1.18 - Correlation and Covariance Matrix
# ---------------------------------------------------------------------
# Pick the numeric columns we want to compare
nums <- students[, c("age", "height", "weight", "nc.score")]

# Correlation matrix (like Data Analysis > Correlation)
round(cor(nums), 3)
#>             age height weight nc.score
#> age       1.000 -0.013 -0.012    0.015
#> height   -0.013  1.000  0.940    0.019
#> weight   -0.012  0.940  1.000    0.013
#> nc.score  0.015  0.019  0.013    1.000

# Covariance matrix (like Data Analysis > Covariance)
round(cov(nums), 2)
#>            age height weight nc.score
#> age      36.79  -0.89  -0.62     0.07
#> height   -0.89 122.71  89.90     0.17
#> weight   -0.62  89.90  74.57     0.09
#> nc.score  0.07   0.17   0.09     0.66

# ---------------------------------------------------------------------
# R1.19 - Skewness
# ---------------------------------------------------------------------
x <- students$age
n <- length(x)

# Sample skewness, the same formula as Excel's SKEW()
z <- (x - mean(x)) / sd(x)
n / ((n - 1) * (n - 2)) * sum(z^3)
#> [1] 4.427823

# Population skewness, the same as Excel's SKEW.P()
zp <- (x - mean(x)) / sqrt(mean((x - mean(x))^2))
mean(zp^3)
#> [1] 4.427016

# Quick check: mean > median means right skew
mean(x);  median(x)
#> [1] 22.54157
#> [1] 21

# ---------------------------------------------------------------------
# R1.20 - Percentiles
# ---------------------------------------------------------------------
h <- students$height

# 90th percentile, same as PERCENTILE.INC (R's default)
quantile(h, 0.90)
#> 90% 
#> 186 

# Same as PERCENTILE.EXC
quantile(h, 0.90, type = 6)
#> 90% 
#> 186 

# Several percentiles at once
quantile(h, c(0.10, 0.50, 0.90))
#> 10% 50% 90% 
#> 157 171 186 

# ---------------------------------------------------------------------
# R1.21 - Quartiles
# ---------------------------------------------------------------------
h <- students$height

# Q1, Q2 (median) and Q3, same as QUARTILE.INC
quantile(h, c(0.25, 0.50, 0.75))
#> 25% 50% 75% 
#> 163 171 180 

# Same as QUARTILE.EXC
quantile(h, c(0.25, 0.50, 0.75), type = 6)
#> 25% 50% 75% 
#> 163 171 180 

# summary() also shows the quartiles
summary(h)
#>    Min. 1st Qu.  Median    Mean 3rd Qu.    Max. 
#>   135.0   163.0   171.0   171.4   180.0   206.0 

# ---------------------------------------------------------------------
# R1.22 - Boxplots
# ---------------------------------------------------------------------
par(mfrow = c(1, 2))

# 1) Height of male vs female students
boxplot(height ~ gender, data = students,
        col = c("darkorange", "steelblue"),
        main = "Male vs Female Heights",
        ylab = "Height (cm)")

# 2) Turkish vs Russian male students
males <- subset(students, gender == "Male" &
                  country %in% c("Turkey", "Russa"))
boxplot(height ~ country, data = males,
        col = c("gray80", "steelblue"),
        main = "Male Heights: Russia vs Turkey",
        ylab = "Height (cm)")

par(mfrow = c(1, 1))

# ---------------------------------------------------------------------
# R1.23 - Using the IQR to Find Outliers
# ---------------------------------------------------------------------
# Heights of male students
h <- students$height[students$gender == "Male"]

q1  <- quantile(h, 0.25, names = FALSE)
q3  <- quantile(h, 0.75, names = FALSE)
iqr <- q3 - q1               # or simply IQR(h)
lower <- q1 - 1.5 * iqr
upper <- q3 + 1.5 * iqr
c(Q1 = q1, Q3 = q3, IQR = iqr, Lower = lower, Upper = upper)
#>    Q1    Q3   IQR Lower Upper 
#>   174   184    10   159   199 

# Suspected outliers: below the lower or above the upper bound
out <- h[h < lower | h > upper]
length(out)           # how many suspected outliers
#> [1] 40
sum(h < lower)        # unusually short
#> [1] 19
sum(h > upper)        # unusually tall
#> [1] 21
