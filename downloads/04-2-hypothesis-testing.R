# 307312 Applied Statistics for Business — Hypothesis testing
# Run sections in order from the course root folder containing data/.
# Download the complete course ZIP for the required CSV files.
# Explanations and output interpretation are on the matching slides.

# --- Critical value or p-value? ---
qt(0.975, df = 39)    # two-tailed critical value at alpha = 0.05

# --- One-sample t test, two tails ---
n <- 40; xbar <- 76.6; s <- 5.5
t_stat <- (xbar - 75) / (s / sqrt(n))
p_value <- 2 * pt(abs(t_stat), df = n - 1,
                  lower.tail = FALSE)
c(t = t_stat, p_value = p_value)

# --- One-sample t test, one tail ---
t_stat <- (520 - 500) / sqrt(340.07 / 30)
c(t = t_stat, critical = qt(0.95, df = 29))
pt(t_stat, df = 29, lower.tail = FALSE)   # p-value

# --- Paired t test: barista training ---
training <- read.csv("data/maroof/barista_training.csv")
t.test(training$before, training$after, paired = TRUE, alternative = "greater")

# --- Independent t test: two cafés ---
sales <- read.csv("data/maroof/branch_sales.csv")
t.test(sales$abdali, sales$sweifieh, var.equal = TRUE)

# --- Welch t test: delivery services ---
delivery <- read.csv("data/maroof/delivery_times.csv")
t.test(delivery$delivery_app, delivery$own_drivers,
       alternative = "greater", conf.level = 0.99)

# --- One-sample proportion test ---
prop.test(140, 200, p = 0.75, correct = FALSE)

# --- Two-sample proportion test ---
prop.test(c(65, 50), c(100, 100), alternative = "greater", correct = FALSE)

# --- Chi-square example: drinks and age ---
drinks <- matrix(c(30, 40, 50, 30, 20, 30),
                 nrow = 3, byrow = TRUE)
test <- chisq.test(drinks, correct = FALSE)
test$expected
test

# --- ANOVA example: three blends ---
ratings <- read.csv("data/maroof/blend_ratings.csv")
aggregate(rating ~ blend, data = ratings, FUN = mean)
summary(aov(rating ~ blend, data = ratings))

# --- Two-way ANOVA ---
weekly <- read.csv("data/maroof/weekly_offer_sales.csv")
aggregate(cups ~ branch + offer, data = weekly, FUN = mean)
summary(aov(cups ~ branch * offer, data = weekly))
