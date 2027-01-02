# Normal Distribution

The normal distribution describes continuous measurements clustered symmetrically around a mean. Its **density** gives the height of the curve, while the **probability** of an interval comes from the area underneath. Even a high peak gives zero probability to any single exact point.

## Probability Density Function

A random variable $X \sim \mathcal{N}(\mu, \sigma^2)$ has the PDF:

$$
f(x) = \frac{1}{\sigma\sqrt{2\pi}} \exp\left(-\frac{(x - \mu)^2}{2\sigma^2}\right)
$$

The mean $\mu$ sets the center. The standard deviation $\sigma>0$ sets the scale, and its square $\sigma^2$ is the variance.

The PDF is symmetric about $\mu$, and its shape is the familiar bell curve. Larger $\sigma$ produces a wider, flatter curve; smaller $\sigma$ produces a taller, narrower one. The peak of the density occurs at $x = \mu$ with value $\frac{1}{\sigma\sqrt{2\pi}}$.

## The Standard Normal Distribution

When $\mu = 0$ and $\sigma = 1$, we get the **standard normal** $Z \sim \mathcal{N}(0, 1)$. Any normal variable can be standardized via the **z-score**:

$$
Z = \frac{X - \mu}{\sigma}
$$

The z-score tells us how many standard deviations $X$ is from the mean. A z-score of 2 means the observation is 2 standard deviations above the mean. Standardization allows us to use a single table or function for all normal distributions.

## The 68-95-99.7 Rule (Empirical Rule)

The empirical rule states that for a normal distribution:

| Range | Probability |
|-------|------------|
| $\mu \pm 1\sigma$ | 68.27% |
| $\mu \pm 2\sigma$ | 95.45% |
| $\mu \pm 3\sigma$ | 99.73% |

This rule provides quick mental estimates for probabilities. An observation more than 3 standard deviations from the mean has less than a 0.3% chance under the normal model, making it a candidate for an outlier or anomaly.

## CDF and Quantile Function

Write $\Phi$ for the **standard normal CDF**. For a measurement with mean $\mu$ and standard deviation $\sigma$, the area to the left of $x$ is

$$
P(X\le x)=\Phi\left(\frac{x-\mu}{\sigma}\right).
$$

If $\mu=14$ and $\sigma=2$, the value $16$ has $z=1$, giving a cumulative probability of about $0.8413$. The lower boundary $12$ has $z=-1$, so the interval between them contains about $0.841345-0.158655=0.682690$ of the probability, or $0.6827$ to four decimal places. Rescaling the measurements changes the boundaries but leaves this area unchanged.

## Central Limit Theorem

The Central Limit Theorem describes the mean $\bar X_n$ of $n$ independent observations from the same population with finite mean $\mu$ and finite, positive variance $\sigma^2$. The standardized mean approaches a standard normal distribution.

$$
\frac{\sqrt n(\bar X_n-\mu)}{\sigma}\xrightarrow{d}\mathcal N(0,1)
$$

For large samples, the mean itself is often well approximated by a normal variable with variance $\sigma^2/n$. The original observations can remain highly skewed.

## Properties of the Normal Distribution

The normal distribution has several convenient properties:

- **Linear combinations**: If $X \sim \mathcal{N}(\mu_1, \sigma_1^2)$ and $Y \sim \mathcal{N}(\mu_2, \sigma_2^2)$ are independent, then $aX + bY \sim \mathcal{N}(a\mu_1 + b\mu_2, a^2\sigma_1^2 + b^2\sigma_2^2)$.
- **Maximum entropy**: Among all distributions with given mean and variance, the normal has the highest entropy, making it the least informative (most conservative) choice.

## Applications in Machine Learning

**Squared error.** Independent normal errors with a common variance make maximizing the likelihood equivalent to minimizing mean squared error. Squared error is also useful under other noise models.

**Batch normalization**: BatchNorm transforms activations to have approximately zero mean and unit variance, stabilizing training and enabling higher learning rates.

**Weight initialization**: Methods like Xavier and He initialization draw weights from normal distributions with carefully chosen variances to maintain stable gradient flow through deep networks.

**Gaussian processes**: A GP defines a distribution over functions where any finite collection of function values is jointly normal. GPs provide uncertainty-aware predictions and are used in Bayesian optimization for hyperparameter tuning.

## Common mistakes to avoid

- **Using variance as the scale.** Distances from the mean are measured in standard deviations.
- **Discarding the sign.** The cumulative probability at a point below the mean is less than one half.
- **Reading density as probability.** A narrow curve can have height above one.
- **Counting only one side.** The interval around the mean extends equally in both directions.