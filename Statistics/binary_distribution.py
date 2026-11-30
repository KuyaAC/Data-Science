#Binary Distribution
#Probability distribution of the number of successes in a sequence of
#independent trials.
#Describe by n and p:
#n = number of trials
#p = probability of success on an individual trial


#Binary outcomes: 0 or 1
from scipy.stats import binom
binom.rvs(# of coins, probability of heads, size=# of trials)

#Sample usage:
#Flip 1 coin with 50% chance pf success 8 times
binom.rvs(1, 0.5, size=8)
#Output: array([0, 1, 1, 0, 1, 0, 1, 0])

#Flip 8 coings with 50% chance of success 1 time
binom.rvs(8, 0.5, size=1)

#Flip 3 coins with 25% chance of success 10 times
binom.rvs(3, 0.25, size=10)

#What is the probability of  getting 7 heads?
#P(heads = 7)
#binom.pmf(num_heads, num_trials, prob_success)
binom.pmf(7, 10, 0.5)
#output: 0.1171875

#What is the probability of  getting 7 heads or less?
#P(heads <= 7)
#binom.cdf(num_heads, num_trials, prob_success)
binom.cdf(7, 10, 0.5)
#output: 0.9453125

#What is the probability of  getting 7 heads or more?
#P(heads >= 7)
#1 - binom.cdf(num_heads-1, num_trials, prob_success)
1 - binom.cdf(6, 10, 0.5)
#output: 0.171875

#Note: Key differences
# PMF values are actual probabilities for single outcomes, and they sum to 1 across all outcomes.
# CDF values always increase (or stay flat) from 0 to 1, and it's defined for any real number, not just integer outcomes.

# Assume that Amir usually works on 3 deals per week, and overall, 
# he wins 30% of deals he works on. Each deal has a binary outcome: 
# it's either lost, or won, so you can model his sales deals with a 
# binomial distribution. 

#Challenge 1:
# Import binom from scipy.stats
from scipy.stats import binom

# Set random seed to 10
np.random.seed(10)

# Simulate 1 deal worked on by Amir, who wins 30% of the deals he works on.
print(binom.rvs(1, 0.3, size=1))

#Challenge 2:
# Import binom from scipy.stats
from scipy.stats import binom

# Set random seed to 10
np.random.seed(10)

# Simulate 1 week of 3 deals
print(binom.rvs(3, 0.3, size=1))



