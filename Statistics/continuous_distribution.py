#Continuous Uniform Distribution
#Probability still = area
      P(4 <= wait time <= 7 ) = 3 * 1/12 = 3/12 or 1/4

#Uniform distribution in python:
#Less than probability:
from scipy.stats import uniform
uniform.cdf(7, 0, 12)
#Output: 0.58333

#Greater than probability:
1 - uniform.cdf(7, 0, 12)
#Output: 0.41666

