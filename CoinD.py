import scipy.stats as stats

prob = 1 - stats.binom.cdf(6,10,0.5)

print(f"Probability of getting more than six heads in 10 flips is: {prob}")