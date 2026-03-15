library(readr)
library(dplyr)
library(readxl)
library(tidyr)
library(ggplot2)

df_124 <- read_csv('C\\BMW_sales_data_2010_2024__1761630000819.csv')
df_124

summary(df_124)

num_cols <- sapply(df_124, is.numeric)
cat_cols <- sapply(df_124, is.character)


print(names(df_124)[num_cols])


print(names(df_124)[cat_cols])


num_cols <- names(df_124)[sapply(df_124, is.numeric)]
cat_cols <- names(df_124)[sapply(df_124, function(x) is.character(x) || is.factor(x))]

print("Numeric columns:")
print(num_cols)
print("Categorical columns:")
print(cat_cols)

missing_summary <- tibble(
  column = names(df_124),
  missing_count = colSums(is.na(df_124)),
  missing_percent = 100 * colSums(is.na(df_124)) / nrow(df_124)
) %>% arrange(desc(missing_count))

print(missing_summary)




df_124 <- df_124 %>%
  mutate(across(where(is.numeric), ~ ifelse(is.na(.), mean(., na.rm=TRUE), .)))


df_124 <- df_124 %>% unite("Model_Year", Model, Year, sep = "_", remove = FALSE)

df_124



classify_price <- function(price) {
  if (is.na(price)) return(NA)
  if (price >= 80000) return("High")
  if (price >= 40000) return("Medium")
  return("Low")
}

price_class <- vector("character", nrow(df_124))
for (i in seq_len(nrow(df_124))) {
  price_class[i] <- classify_price(df_124$Price_USD[i])
}
df_124$Price_Level <- price_class
cat("Price level sample counts:\n")
print(table(df_124$Price_Level))


compute_my_stat <- function(x, stat = "mean") {
  if (stat == "mean") return(mean(x, na.rm = TRUE))
  if (stat == "median") return(median(x, na.rm = TRUE))
  if (stat == "sd") return(sd(x, na.rm = TRUE))
  stop("Unsupported stat")
}
cat("Mean Price:", compute_my_stat(df_124$Price_USD, "mean"), "\n")



p1 <- df_124 %>% group_by(Region) %>% summarise(mean_price = mean(Price_USD, na.rm=TRUE)) %>%
  ggplot(aes(x=reorder(Region, -mean_price), y=mean_price)) +
  geom_col() + labs(title="Mean Price by Region by 124", x="Region", y="Mean Price") +
  theme_minimal()
ggsave("mean_price_by_region124.png", p1, width=10, height=6)

p1




p2 <- ggplot(df_124, aes(x = Price_USD)) + geom_histogram(bins=25) + labs(title="Price Distribution by 124")
ggsave("price_histogram_r124.png", p2, width=8, height=5)

p2



p3 <- ggplot(df_124, aes(x = Fuel_Type, y = Price_USD)) + geom_boxplot() + labs(title="Price by Fuel Type(124)")
ggsave("price_by_fuel_boxplot124.png", p3, width=10, height=6)

p3



p4 <- ggplot(df_124, aes(x=Price_USD, y=Sales_Volume, color=Fuel_Type, size=Engine_Size_L)) +
  geom_point(alpha=0.7) + labs(title="Price vs Sales Volume(124)")
ggsave("price_vs_sales_scatter_r124.png", p4, width=8, height=6)

p4


year_sales <- df_124 %>% group_by(Year) %>% summarise(total_sales = sum(Sales_Volume, na.rm=TRUE))
p5 <- ggplot(year_sales, aes(x=Year, y=total_sales)) + geom_line() + geom_point() + labs(title="Yearly Sales(124)")
ggsave("yearly_sales_r124.png", p5, width=10, height=5)

year_sales



write_csv(df_124, "BMW_cleaned_R.csv")
cat("Saved cleaned dataset as BMW_cleaned_R.csv\n")


cat(paste("\nTotal Rows:", nrow(df), " | Total Columns:", ncol(df), "\n"))
cat(paste("Numeric Columns:", length(num_cols), "\n"))
cat(paste("Non-numeric Columns:", ncol(df) - length(num_cols), "\n"))
