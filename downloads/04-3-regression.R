# 307312 Applied Statistics for Business — Regression
# Run sections in order from the course root folder containing data/.
# Download the complete course ZIP for the required CSV files.
# Explanations and output interpretation are on the matching slides.

# --- The house data ---
houses <- read.csv("data/inferential-statistics/houses.csv")
simple <- lm(price ~ size, data = houses)
plot(price ~ size, data = houses, pch = 16,
     xlab = "Size (sq ft)", ylab = "Price ($000)")
abline(simple, col = "#7a1f3d", lwd = 2)

# --- Fitting the model in R ---
summary(simple)

# --- Evaluating the model and predicting (1) ---
confint(simple)["size", ]

# --- Evaluating the model and predicting (2) ---
predict(simple, data.frame(size = 1750))

# --- Multiple regression ---
houses$location <- factor(houses$location)
multiple <- lm(price ~ size + bedrooms + age + location, data = houses)
round(summary(multiple)$coefficients, 3)
c(R2 = summary(multiple)$r.squared, adj_R2 = summary(multiple)$adj.r.squared)

# --- Ma'roof iced-coffee data ---
iced <- read.csv("data/maroof/iced_coffee_days.csv")
iced_simple <- lm(cups ~ temperature, data = iced)
plot(cups ~ temperature, data = iced, pch = 16,
     xlab = "Maximum temperature (°C)", ylab = "Iced-coffee cups sold")
abline(iced_simple, col = "#7a1f3d", lwd = 2)

# --- Ma'roof simple regression ---
summary(iced_simple)

# --- Ma'roof interval and prediction ---
confint(iced_simple)["temperature", ]
predict(iced_simple, data.frame(temperature = 30))

# --- Ma'roof multiple regression ---
iced_multiple <- lm(cups ~ temperature + weekend + promotion, data = iced)
round(summary(iced_multiple)$coefficients, 3)
c(R2 = summary(iced_multiple)$r.squared, adj_R2 = summary(iced_multiple)$adj.r.squared)

# --- Checking the assumptions in R ---
par(mfrow = c(1, 2), mar = c(4, 4, 3, 1))
plot(fitted(simple), resid(simple), pch = 16,
     xlab = "Fitted price", ylab = "Residual", main = "Residuals vs fitted")
abline(h = 0, lty = 2)
qqnorm(resid(simple), pch = 16, main = "Normal Q-Q plot")
qqline(resid(simple), col = "#7a1f3d", lwd = 2)
