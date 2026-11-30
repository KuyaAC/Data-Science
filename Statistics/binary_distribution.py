#Binary outcomes: 0 or 1
from scipy.stats import binom
binom.rvs(# of coins, probability of heads, size=# of trials)

#Sample usage:
#Flip 1 coin with 50% chance pf success 8 times
binom.rvs(1, 0.5, size=8)
#Output: array([0, 1, 1, 0, 1, 0, 1, 0])

