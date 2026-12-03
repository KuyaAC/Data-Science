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

# Context: Since each deal Amir worked on (both won and lost) was different, 
# each was worth a different amount of money. These values are stored in the 
# amount column of amir_deals and follow a normal distribution with a mean 
# of 5000 dollars and a standard deviation of 2000 dollars. 

#Challenge 2:
# What's the probability of Amir closing a deal worth less than $7500?
# Probability of deal < 7500
prob_less_7500 = norm.cdf(7500, 5000, 2000)
print(prob_less_7500) # 0.8906519641720327

#Challenge 3:
# What's the probability of Amir closing a deal worth more than $1000?
prob_more_1000 = 1 - norm.cdf(1000, 5000, 2000)
print(prob_more_1000) # 0.9999997133484281

#Challenge 4:
# Probability of deal between 3000 and 7000?
prob_3000_to_7000 = norm.cdf(7000, 5000, 2000) - norm.cdf(3000, 5000, 2000)
print(prob_3000_to_7000) # 0.6826894921370859

#Challenge 5:
# Calculate amount that 25% of deals will be less than
pct_25 = norm.ppf(0.25, 5000, 2000)
print(pct_25) # 3535.533905932738

# The company's financial analyst is predicting that next quarter, 
# the worth of each sale will increase by 20% and the volatility, 
# or standard deviation, of each sale's worth will increase by 30%. 

# Challenge 6:
# Calculate new average amount
new_mean = 5000 + (5000*0.20)

# Calculate new standard deviation
new_sd = 2000 + (2000*0.30)

# Simulate 36 new sales
new_sales = norm.rvs(new_mean, new_sd, size=36)

# Create histogram and show
plt.hist(new_sales)
plt.show()