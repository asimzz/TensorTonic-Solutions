# T-Test (One Sample)

The **one-sample t-test** tests whether a sample mean differs significantly from a hypothesized value $\mu_0$ when the population standard deviation is **unknown** and must be estimated from the data. This is far more common in practice than the z-test, since we rarely know $\sigma$ in advance.

## Student's t-Distribution

Suppose the null mean $\mu_0$ is correct and the $n$ observations are independent draws from one normal population. Replacing the population standard deviation $\sigma$ with the sample standard deviation $s$ gives a **t-distribution** with $n-1$ degrees of freedom.

$$
t = \frac{\bar{x} - \mu_0}{s / \sqrt{n}} \sim t_{n-1}
$$

The t-distribution has **heavier tails** because a small sample can underestimate the spread, making the standardized difference unusually large. As sample size grows, $s$ becomes more stable and the t-distribution approaches the standard normal.

## Degrees of Freedom

The degrees of freedom $df = n - 1$ represent the number of independent pieces of information available to estimate variability. We lose one degree of freedom because we used the data to estimate $\bar{x}$ before computing $s$. The $n$ deviations $x_i - \bar{x}$ must sum to zero, so only $n-1$ are free to vary.

## How sample size changes the evidence

For $n=10$, $\bar x=8$, $\mu_0=6$ and $s=\sqrt{10}$, the standard error is $1$, giving $t=2$. With nine degrees of freedom the two-sided probability $2P(T_9>|t|)$ is about $0.077$. The same standardized distance under a standard normal curve would give about $0.046$. At a 5% threshold, ignoring the uncertainty in the spread would change the decision.

## Confidence Interval

The $(1-\alpha)$ confidence interval is:

$$
\bar{x} \pm t_{\alpha/2, n-1} \cdot \frac{s}{\sqrt{n}}
$$

Note that $t_{\alpha/2, n-1} > z_{\alpha/2}$ for finite $n$, so t-based confidence intervals are wider than z-based intervals. This appropriately reflects the extra uncertainty from estimating $\sigma$. For example, with $n = 10$ and 95% confidence, the t critical value is 2.262 compared to the z value of 1.960.

## Paired t-Test

When data come in pairs (before/after measurements, matched subjects), the **paired t-test** applies the one-sample t-test to the differences $d_i = x_{i,\text{after}} - x_{i,\text{before}}$:

$$
t = \frac{\bar{d}}{s_d / \sqrt{n}}
$$

This tests whether the mean difference is zero. A positive association between paired measurements can reduce the variability of their difference, improving precision. Each pair must be independent of the other pairs.

## Effect Size: Cohen's d

The standardized effect size for a one-sample t-test is:

$$
d = \frac{\bar{x} - \mu_0}{s}
$$

Convention classifies $|d| = 0.2$ as small, $|d| = 0.5$ as medium, and $|d| = 0.8$ as large. Reporting effect sizes alongside p-values gives a complete picture of both statistical and practical significance.

## Assumptions

1. **Independence**: Observations are independent of each other

2. **Normality.** The exact t reference assumes normal observations or normal paired differences. Strong skew can affect the approximation even for samples larger than 30.

3. **No extreme outliers**: Heavy outliers can inflate $s$ and distort results. Consider robust alternatives like the Wilcoxon signed-rank test when outliers are present

## Applications

**Comparing model performances.** A paired test can compare scores on independent tasks. Ordinary cross-validation folds share training examples, so treating fold differences as independent may overstate precision.

**Feature significance**: Testing whether a feature's coefficient differs significantly from zero in a regression model uses t-tests (this is what the standard regression output reports).

**Pre/post analysis**: Evaluating whether a system change (new algorithm, updated data pipeline) significantly altered a metric by comparing matched before-and-after measurements.

## Common mistakes to avoid

- **Using the population variance denominator.** Estimating the mean leaves one fewer independent deviation.
- **Using normal tails.** Estimating the spread produces heavier tails, especially in small samples.
- **Counting one tail.** A departure in either direction matters in this test.
- **Treating paired measurements as independent.** The spread of the differences depends on how measurements within each pair move together.