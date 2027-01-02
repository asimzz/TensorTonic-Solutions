# Monte Carlo Pi Estimation

Monte Carlo methods use randomness to solve problems that might be deterministic in principle. Estimating $\pi$ via random sampling is the classic introduction to this powerful family of techniques that underpins much of modern computational statistics and machine learning. The name comes from the Monte Carlo casino in Monaco, reflecting the role of chance in these methods.

## The Geometric Argument

Consider a unit square $[0, 1] \times [0, 1]$ with a quarter-circle of radius 1 inscribed inside it. The area of the quarter-circle is $\frac{\pi}{4}$, while the area of the square is $1$. If we uniformly sample random points in the square, the probability that a point falls inside the quarter-circle equals the ratio of areas:

$$
P(\text{inside}) = \frac{\text{Area of quarter-circle}}{\text{Area of square}} = \frac{\pi}{4}
$$

A point $(x, y)$ lies inside the quarter-circle if and only if $x^2 + y^2 \leq 1$. By counting the fraction of random points that satisfy this condition and multiplying by 4, we obtain an estimate:

$$
\hat{\pi} = 4 \cdot \frac{\text{points inside}}{\text{total points}}
$$

## Convergence and Error Analysis

The **Law of Large Numbers** explains why the estimate approaches $\pi$ as the number of independent points grows. For example, 17 hits in 20 draws give $4(17/20)=3.4$ with absolute error about $0.2584$. The next hit would raise the estimate to $4(18/21)$ and increase this particular error.

The standard error of the estimate can be derived from the Bernoulli variance. Each point is an independent trial with success probability $p = \pi/4$. The variance of the indicator is $p(1-p)$, so:

$$
SE(\hat{\pi}) = 4 \cdot \sqrt{\frac{p(1-p)}{n}} = \frac{4\sqrt{p(1-p)}}{\sqrt{n}}
$$

For $10{,}000$ points the standard error is about $0.0164$. Quadrupling the number of points halves this standard error. It cannot guarantee any particular decimal digit or a smaller absolute error in a single run.

## Variance Reduction Techniques

Several techniques can improve convergence beyond naive sampling:

- **Stratified sampling**: Divide the domain into a grid of subregions and sample a fixed number of points within each cell. This ensures uniform coverage across the domain and reduces the clustering effects that random sampling can produce, lowering variance without additional computational cost.
- **Importance sampling**: Sample more densely from regions that contribute more to the quantity being estimated, then reweight each sample to correct for the non-uniform sampling density. This is especially powerful when the integrand has large variations.
- **Antithetic variables**: For each sample $(x, y)$, also use $(1-x, 1-y)$. These paired samples introduce negative correlation that reduces the overall variance of the estimate.
- **Quasi-Monte Carlo**: Replace pseudo-random sequences with low-discrepancy sequences (Sobol, Halton) that cover the space more evenly, achieving convergence rates up to $O(1/n)$ in favorable cases.

## The Monte Carlo Principle

The deeper principle is that Monte Carlo methods convert integration problems into averaging problems. For any integrable function $f$ over a domain $D$:

$$
\int_D f(x) \, dx \approx \frac{|D|}{n} \sum_{i=1}^{n} f(x_i)
$$

Here $x_i$ are independent uniform draws and $|D|$ is the volume of the domain. The quarter-circle example uses a function that returns one inside the region and zero outside. With finite variance the standard error decreases as $1/\sqrt n$ in any dimension, though the variance itself can depend strongly on dimension.

## Applications in Machine Learning

Monte Carlo methods are pervasive in ML. **Markov Chain Monte Carlo (MCMC)** methods like Metropolis-Hastings and Hamiltonian Monte Carlo enable Bayesian inference for complex models where posterior distributions are analytically intractable. In **reinforcement learning**, Monte Carlo policy evaluation estimates value functions by averaging returns from sampled trajectories. Monte Carlo integration powers the reparameterization trick in variational autoencoders and is used for computing marginal likelihoods in model selection. Even **dropout** in neural networks can be interpreted as approximate Bayesian inference via Monte Carlo sampling of sub-network architectures. In quantitative finance, Monte Carlo simulation is the standard method for pricing complex derivatives and estimating portfolio risk metrics like Value-at-Risk.

## Common mistakes to avoid

- **Sampling a different square.** The area ratio depends on the region from which points are drawn.
- **Reusing one coordinate.** The resulting points lie along a diagonal instead of covering the square.
- **Reporting the hit fraction.** The quarter circle occupies only a quarter of the full disk's area.
- **Expecting steady improvement.** Additional draws can temporarily increase the absolute error.