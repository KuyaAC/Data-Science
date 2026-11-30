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

