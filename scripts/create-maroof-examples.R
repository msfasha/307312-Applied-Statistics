# Create the illustrative Ma'roof Coffee data used by the Part 4.2 and 4.3 slides.
# The values are SIMULATED teaching data with fixed seeds, not Ma'roof company records.
# Run from the course root:  Rscript scripts/create-maroof-examples.R
# The means and spreads follow the Ma'roof examples in the Part 3 and 4.1 decks
# (drink preparation time about 70 s, SD 6 s; delivery time about 74 min, SD 8 min).

dir.create("data/maroof", showWarnings = FALSE)
save <- function(data, name) {
  write.csv(data, file.path("data/maroof", name), row.names = FALSE)
}

# Paired t test: the same 20 baristas timed before and after a training course (seconds per drink).
set.seed(101)
before <- round(rnorm(20, mean = 70, sd = 6))
after <- round(before - rnorm(20, mean = 3, sd = 4))
save(data.frame(barista = 1:20, before = before, after = after), "barista_training.csv")

# Pooled t test: daily sales (JD) on 30 days at the Abdali and Sweifieh cafes.
set.seed(102)
save(data.frame(day = 1:30,
                abdali = round(rnorm(30, mean = 1450, sd = 150)),
                sweifieh = round(rnorm(30, mean = 1330, sd = 150))),
     "branch_sales.csv")

# Welch t test: delivery times (minutes) of 30 orders by Ma'roof drivers and 30 by a delivery app.
set.seed(5)
save(data.frame(order = 1:30,
                own_drivers = round(rnorm(30, mean = 74, sd = 8)),
                delivery_app = round(rnorm(30, mean = 77, sd = 4))),
     "delivery_times.csv")

# One-way ANOVA: 15 tasters, 5 randomly assigned to each blend, rate the blend out of 100.
set.seed(104)
blend <- rep(c("Classic", "Cardamom", "Dark"), each = 5)
save(data.frame(taster = 1:15, blend = blend,
                rating = round(rnorm(15, mean = c(Classic = 84, Cardamom = 79, Dark = 91)[blend], sd = 3))),
     "blend_ratings.csv")

# Two-way ANOVA: weekly iced-coffee cups sold, by branch and by whether a discount offer ran (4 weeks each).
set.seed(105)
grid <- expand.grid(week = 1:4, offer = c("None", "Discount"), branch = c("Abdali", "Sweifieh"))
centre <- c(Abdali.None = 300, Abdali.Discount = 360, Sweifieh.None = 250, Sweifieh.Discount = 275)
grid$cups <- round(rnorm(nrow(grid), mean = centre[paste(grid$branch, grid$offer, sep = ".")], sd = 15))
save(grid[c("branch", "offer", "week", "cups")], "weekly_offer_sales.csv")

# Regression: iced-coffee cups sold on 30 days at the Abdali cafe, with the day's
# maximum temperature (degrees C), weekend (1 = Friday or Saturday) and promotion (1 = yes).
set.seed(106)
temperature <- round(runif(30, min = 18, max = 36))
weekend <- rep(c(0, 0, 0, 0, 0, 1, 1), length.out = 30)
promotion <- rbinom(30, size = 1, prob = 0.3)
cups <- round(40 + 6 * temperature + 30 * weekend + 20 * promotion + rnorm(30, sd = 18))
save(data.frame(day = 1:30, temperature = temperature, weekend = weekend,
                promotion = promotion, cups = cups),
     "iced_coffee_days.csv")
