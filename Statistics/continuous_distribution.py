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


P(4 <= wait time <= 7 ) = uniform.cdf(7, 0, 12) - uniform.cdf(4, 0, 12)
P(0 <= wait time <= 12) = uniform.cdf(12, 0, 12) - uniform.cdf(0, 0, 12)

#Generationg random numbers from a uniform distribution:
#Generate 10 random numbers from a uniform distribution between 0 and 12:
from scipy.stats import uniform
uniform.rvs(0, 12, size = 10)

#Challenge 1:
# Min and max wait times for back-up that happens every 30 min
min_time = 0
max_time = 30

# Import uniform from scipy.stats
from scipy.stats import uniform

# Calculate probability of waiting less than 5 mins
prob_less_than_5 = uniform.cdf(5, 0, 30)
print(prob_less_than_5)

#Challenge 2:
# Min and max wait times for back-up that happens every 30 min
min_time = 0
max_time = 30

# Import uniform from scipy.stats
from scipy.stats import uniform

# Calculate probability of waiting more than 5 mins
prob_greater_than_5 = 1 - uniform.cdf(5, 0, 30)
print(prob_greater_than_5)

#Challenge 3:
# Min and max wait times for back-up that happens every 30 min
min_time = 0
max_time = 30

# Import uniform from scipy.stats
from scipy.stats import uniform

# Calculate probability of waiting 10-20 mins
prob_between_10_and_20 = uniform.cdf(20, 0, 30) - uniform.cdf(10, 0, 30)
print(prob_between_10_and_20)

#Challenge 4: 
# Set random seed to 334
np.random.seed(334)

# Import uniform
from scipy.stats import uniform

# Generate 1000 wait times between 0 and 30 mins
wait_times = uniform.rvs(0, 30, size=1000)

# Create a histogram of simulated times and show plot
plt.hist(wait_times)
plt.show()