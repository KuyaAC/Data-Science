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
