#Normal distribution
# - It is symmentrical about the mean
# - The area under the curve is equal to 1
# - the probability never hits 0.

#structural properties of the normal distribution:
from scipy.stats import norm
#What percent of women are shorter than 154 cm?
# Syntax: norm.cdf(x, loc=mean, scale=standard_deviation)
norm.cdf(154,161,7) # 0.15865525393145707

#What percent of women are taller than 154 cm?
1 - norm.cdf(154,161,7) # 0.841344746

#what percent of women are between 154 cm and 168 cm?
norm.cdf(168,161,7) - norm.cdf(154,161,7) # 0.6826894921370859

#What height are 90% of women shorter than?
# Syntax: norm.ppf(percentile, loc=mean, scale=standard_deviation)
norm.ppf(0.90,161,7) # 169.526158450

#What height are 90% of women taller than?
1 - norm.ppf(0.90,161,7) # 52.47384154999999
#or
norm.ppf((1-0.90),161,7) # 52.47384154999999

#Generating random numbers from a normal distribution
# Syntax: norm.rvs(loc=mean, scale=standard_deviation, size=number_of_random_numbers)
norm.rvs(161,7,size=10) # array([163., 161. , 157. , 163. , 155. , 160....)

#Challenge 1:
# Histogram of amount with 10 bins and show plot
amir_deals['amount'].hist(bins=10)
plt.show()
