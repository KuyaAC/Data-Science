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

