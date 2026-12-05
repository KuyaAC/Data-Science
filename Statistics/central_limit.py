# Rolling dice 5 times 10 times
sample_means = []
for i in range(10):
      samp_5 = die.sample(5, replace=True)
      sample_means.append(np.mean(samp_5))
print(sample_means)
#output: [3.2, 3.4, 3.6, 3.8, 3.0, 4.0, 2.8, 3.4, 3.6, 3.2]

# 1000 samples of 5 rolls
sample_means = []
for i in range(1000):
      samp_5 = die.sample(5, replace=True)
      sample_means.append(np.mean(samp_5))
# Histogram of sample means with 10 bins and show plot
plt.hist(sample_means, bins=10)    

# Central Limit Theorem states the sampling distribution of a statistic
# becomes closer to a normal distribution as the sample size increases, 
# regardless of the population's distribution.

#Challenge 1:
# Create a histogram of num_users and show
amir_deals['num_users'].hist()
plt.show()

#Challenge 2:
# Set seed to 104
np.random.seed(104)

# Sample 20 num_users with replacement from amir_deals
samp_20 = amir_deals['num_users'].sample(20, replace = True)
# Take mean of samp_20
print(np.mean(samp_20))

#Challenge 3:
# Set seed to 104
np.random.seed(104)

# Sample 20 num_users with replacement from amir_deals and take mean
samp_20 = amir_deals['num_users'].sample(20, replace=True)
np.mean(samp_20)

sample_means = []
# Loop 100 times
for i in range(100):
  # Take sample of 20 num_users
  samp_20 = amir_deals['num_users'].sample(20, replace=True)
  # Calculate mean of samp_20
  samp_20_mean = np.mean(samp_20)
  # Append samp_20_mean to sample_means
  sample_means.append(samp_20_mean)
  
print(sample_means)

#Challenge 4:
# Set seed to 104
np.random.seed(104)

sample_means = []
# Loop 100 times
for i in range(100):
  # Take sample of 20 num_users
  samp_20 = amir_deals['num_users'].sample(20, replace=True)
  # Calculate mean of samp_20
  samp_20_mean = np.mean(samp_20)
  # Append samp_20_mean to sample_means
  sample_means.append(samp_20_mean)
  
# Convert to Series and plot histogram
sample_means_series = pd.Series(sample_means)
sample_means_series.hist()
# Show plot
plt.show()

#Challenge 5:
# Set seed to 321
np.random.seed(321)

sample_means = []
# Loop 30 times to take 30 means
for i in range(30):
  # Take sample of size 20 from num_users col of all_deals with replacement
  cur_sample = all_deals['num_users'].sample(20, replace=True)
  # Take mean of cur_sample
  cur_mean = np.mean(cur_sample)
  # Append cur_mean to sample_means
  sample_means.append(cur_mean)

# Print mean of sample_means
print(np.mean(sample_means))

# Print mean of num_users in amir_deals
print(np.mean(amir_deals['num_users']))
