# Exponential distribution (continuous distribution)
# Probability of time between poisson events:
# Example:
# Probability of > 1 day between adoptions
# Probability of < 10 minutes between restaurant arrivals
# Use lambda (λ) rate = 1/mean time between events

# Example:
# On average, one custoemer service ticket is created every 2 minutes.
#  - λ = 0.5 tickets per minute

# To calculate:
# 1 / λ = 1 requests per 2 minutes
# 1 / 0.5 = 2 minutes

# P(wait time <= 1 minute) = P(X <= 1)
from scipy.stats import expon
expon.cdf(1, scale=2)  # P(X <= 1)
# Output: 0.3934693402873666

# P(wait time > 4 minutes) = P(X > 4)
from scipy.stats import expon
1 - expon.cdf(4, scale=2)  # P(X > 4
# Output: 0.1353352832366127

# P(wait time between 1 and 4 minutes) = P(1 < X < 4)
from scipy.stats import expon
expon.cdf(4, scale=2) - expon.cdf(1, scale=2)  # P(1 < X < 4)
# Output: 0.3934693402873666


# Student t-distribution (continuous distribution)
# Similar to normal distribution, but with heavier tails. Used when sample size is small and population standard deviation is unknown.
# Has a degrees of freedom parameter (df) that affects the shape of the distribution.
# lower df = heavier tails, higher df = closer to normal distribution.
# higher df = closer to normal distribution.


# Log normal distribution
# Variable whose logarithm is normally distributed.
# Example: length of chess games, stock prices, income distribution.



# Context for the challege:
# To further evaluate Amir's performance, you want to know how much time 
# it takes him to respond to a lead after he opens it. On average, 
# he responds to 1 request every 2.5 hours.

# Challenge 1:
# Import expon from scipy.stats
from scipy.stats import expon

# Print probability response takes < 1 hour
print(expon.cdf(1, scale=2.5))

# Challenge 2:
# Import expon from scipy.stats
from scipy.stats import expon

# Print probability response takes > 4 hours
print(1 - expon.cdf(4, scale=2.5))

# Challenge 3:
# Import expon from scipy.stats
from scipy.stats import expon

# Print probability response takes 3-4 hours
print(expon.cdf(4, scale=2.5) - expon.cdf(3, scale=2.5))





