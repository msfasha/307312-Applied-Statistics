# Ma'roof Coffee teaching data (Parts 4.2 and 4.3)

Ma'roof Coffee is the running business case of the course. These files are **simulated,
illustrative teaching data**, not records from the company. They are created with fixed random
seeds by `scripts/create-maroof-examples.R`, so running that script recreates them exactly.

| CSV | Used in | Rows | Variables and units |
|---|---|---:|---|
| barista_training.csv | 4.2 paired t test | 20 | barista number; drink preparation time before and after training (seconds per drink) |
| branch_sales.csv | 4.2 pooled t test | 30 | day number; daily sales at the Abdali and Sweifieh cafés (JD) |
| delivery_times.csv | 4.2 Welch t test | 30 | order number; delivery time by Ma'roof drivers and by a delivery app (minutes) |
| blend_ratings.csv | 4.2 one-way ANOVA | 15 | taster number; blend (Classic, Cardamom, Dark); rating out of 100 |
| weekly_offer_sales.csv | 4.2 two-way ANOVA | 16 | branch; offer (None, Discount); week; iced-coffee cups sold that week |
| iced_coffee_days.csv | 4.3 regression | 30 | day; maximum temperature (°C); weekend (1 = Friday or Saturday); promotion (1 = yes); iced-coffee cups sold at Abdali |

The one-sample, proportion and chi-square examples on the 4.2 slides use summary values or
counts printed on the slides.
