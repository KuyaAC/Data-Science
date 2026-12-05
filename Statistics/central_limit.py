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
