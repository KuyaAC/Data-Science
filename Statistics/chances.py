#Measuring Chances:
#What is the probability of an event happening?
#Probability = number of favorable outcomes / total number of outcomes

#Setting random seed for reproducibility
np.random.seed(10)
sales_counts.sample()
#Output: random name selected from the sales_counts DataFrame


#Sampling with/without replacement in python:
sales_counts.sample(5, replace = True) #with replacement
sales_counts.sample(5, replace = False) #without replacement

# SAMPLING METHODS

# 1. WITH REPLACEMENT
# - Selected items are returned to the population.
# - The same item can be selected multiple times.
# Examples: Flipping a coin 3 times, rolling a die twice.

# 2. WITHOUT REPLACEMENT
# - Selected items are NOT returned to the population.
# - The same item cannot be selected again.
# Examples: Picking 3 people from 20, dealing cards, selecting products.

# PYTHON FUNCTIONS
import random

# With replacement
random.choices([1, 2, 3, 4, 5], k=3)

# Without replacement
random.sample([1, 2, 3, 4, 5], k=3)

# KEY DIFFERENCE:
# choices() = With replacement
# sample()  = Without replacement


#Kind of events:
#Independent events: the outcome of one event does not affect the outcome of another event.
#Dependeeeeent events: the outcome of one event affects the outcome of another event.

#Challenge 1:
# Count the deals for each product
counts = amir_deals['product'].value_counts()

# Calculate probability of picking a deal with each product
probs = counts / amir_deals.shape[0]
print(probs)

 #Challenge 2:
 # Set random seed
np.random.seed(24)

# Sample 5 deals without replacement
sample_without_replacement = amir_deals.sample(5, replace = False)
print(sample_without_replacement)

# Challenge 2.5:
# Set random seed
np.random.seed(24)

# Sample 5 deals with replacement
sample_with_replacement = amir_deals.sample(5, replace = True)
print(sample_with_replacement)

#Probability Distribution:
#Describe the probability of each possible outcome in a scenario.
#Expected Value: Mean of a probability distribution:

#Probability = area
P (die roll) <= 2 = 1/3 (1/6 + 1/6)

#Challenge 1:
# Create probability distribution
size_dist = restaurant_groups['group_size'].value_counts() / len(restaurant_groups)

# Reset index and rename columns
size_dist = size_dist.reset_index()
size_dist.columns = ['group_size', 'prob']

print(size_dist)

#Challenge 1.5:
# Create probability distribution
size_dist = restaurant_groups['group_size'].value_counts() / restaurant_groups.shape[0]
# Reset index and rename columns
size_dist = size_dist.reset_index()
size_dist.columns = ['group_size', 'prob']

# Calculate expected value
expected_value = np.sum(size_dist['group_size'] * size_dist['prob'])
print(expected_value)

#Challenge 2:
# Create probability distribution
size_dist = restaurant_groups['group_size'].value_counts() / restaurant_groups.shape[0]
# Reset index and rename columns
size_dist = size_dist.reset_index()
size_dist.columns = ['group_size', 'prob']

# Expected value
expected_value = np.sum(size_dist['group_size'] * size_dist['prob'])

# Subset groups of size 4 or more
groups_4_or_more = size_dist[size_dist['group_size'] >= 4]

# Sum the probabilities of groups_4_or_more
prob_4_or_more = groups_4_or_more['prob'].sum()

print(prob_4_or_more)





