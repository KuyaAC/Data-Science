# Poisson process:
# Events appear to happen at a certain rate, but completelt at random.
# Sample: Number of people arriving at restaurant.


# Poisson distribution:
# Probability of some # of events occurring over a fixed period of time, given the average number of events per that time period.
# Example: Probability of >= 5 animals adopted from an animal shelter per week.

# Lambda (λ) = average number of events per time period.

# Probability of a single value:
# If the average # of adoptions per week is 8,
# What is the P(# adoptions in a week = 5)?
from scipy.stats import poisson
poisson.pmf(5, 8)
# Output: 0.0915781944436709

# Probability of a range of values:
# What is the P(# adoptions in a week <= 5)?
poisson.cdf(5, 8)
# Output: 0.1911532892460434

# What is the P(# adoptions in a week >= 5)?
1 - poisson.cdf(5, 8)
# Output: 0.8088467107539566

# Sampling from a poisson distribution:
# Sample 10 values from a poisson distribution with λ = 8
from scipy.stats import poisson
poisson.rvs(8, size=10)
#output: array([ 7,  9,  6,  8, 10,  5, 11,  8, 12,  4])


# Challenge 1:
# Import poisson from scipy.stats
from scipy.stats import poisson

# Probability of 5 responses
prob_5 = poisson.pmf(5, 4)

print(prob_5)

