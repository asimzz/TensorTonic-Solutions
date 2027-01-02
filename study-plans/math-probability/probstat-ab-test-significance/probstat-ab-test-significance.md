# A/B Test Significance

An **A/B test** compares two variants (control vs treatment) to determine whether the treatment produces a statistically significant change in a binary outcome such as conversion rate, click-through rate, or signup rate. It is the standard method for data-driven product decisions.

## Setup

Let $p_c = X_c / n_c$ be the control conversion rate and $p_t = X_t / n_t$ be the treatment conversion rate, where $X$ is the number of conversions and $n$ is the number of visitors.

Let $\pi_c$ and $\pi_t$ denote the underlying probabilities. The hypothesis concerns these probabilities because the observed rates can differ by chance.

$$
H_0:\pi_c=\pi_t\qquad H_a:\pi_c\ne\pi_t
$$

For example, 10 conversions from 100 control visits and 30 from 200 treatment visits give observed rates of $0.10$ and $0.15$. The difference is $0.05$, or five percentage points.

## Pooled Proportion

Under $H_0$, both groups have the same conversion rate. We estimate it with the **pooled proportion**:

$$
\hat{p} = \frac{X_c + X_t}{n_c + n_t}
$$

The example gives $40/300\approx0.1333$. Averaging the rates equally would give $0.125$, assigning too much weight to the smaller control group.

## Test Statistic

The two-proportion z-statistic is:

$$
z = \frac{p_t - p_c}{\sqrt{\hat{p}(1-\hat{p})\left(\frac{1}{n_c} + \frac{1}{n_t}\right)}}
$$

For independent observations with enough expected conversions and non-conversions in each group, the null distribution of $z$ is approximately standard normal. The example gives a standard error near $0.0416$ and $z\approx1.20$. The two-sided p-value is about $0.23$, so this difference is plausible under the null.

## Lift

For a positive control rate the **lift** describes relative improvement.

$$
\text{lift} = \frac{p_t - p_c}{p_c}
$$

A lift of 0.05 means the treatment increased the conversion rate by 5% relative to control. Lift communicates practical significance. A statistically significant result with 0.1% lift may not justify the engineering cost of implementation. Always consider minimum detectable effect (MDE) during planning.

## Confidence Interval for the Difference

A $(1-\alpha)$ CI for $p_t - p_c$ (not using the pooled proportion, since we want to estimate the actual difference):

$$
p_t - p_c \pm z_{\alpha/2} \sqrt{\frac{p_c(1-p_c)}{n_c} + \frac{p_t(1-p_t)}{n_t}}
$$

This approximate interval gives a range of plausible differences. A range from $0.001$ to $0.030$ favors treatment, though the smallest plausible improvement may have little practical value.

## Sample Size Planning

For equal group sizes and planned rates $p_c,p_t$, an approximate sample size **per group** for a difference $\delta=p_t-p_c$ uses upper-tail critical values for significance level $\alpha$ and target power $1-\beta$.

$$
n \approx \frac{(z_{\alpha/2} + z_\beta)^2 \cdot [p_c(1-p_c) + p_t(1-p_t)]}{\delta^2}
$$

With planned rates of 5% and 6%, the sum of the two rate variances is $0.0475+0.0564=0.1039$. At 80% power and a two-sided 5% level, the formula gives roughly $(1.96+0.84)^2(0.1039)/0.01^2$, about 8,150 visitors per group.

## Practical vs Statistical Significance

A result can be statistically significant but practically meaningless (tiny effect, huge sample) or practically important but statistically insignificant (meaningful effect, insufficient sample). Always consider both. The confidence interval bridges this gap by showing the range of plausible effect sizes.

## Sequential Testing and Peeking

Stopping a fixed-duration experiment as soon as the p-value falls below a threshold increases the false positive rate. Sequential designs account for interim analyses when setting decision boundaries.

## Applications

**Product experimentation**: Tech companies run thousands of A/B tests annually to optimize user experience, pricing, and features.

**Conversion optimization**: Testing landing pages, email subject lines, checkout flows, and recommendation algorithms.

**Multi-armed bandits**: An alternative to A/B testing that adaptively allocates traffic to better-performing variants, trading off exploration and exploitation rather than waiting for a fixed-horizon test to conclude.

## Common mistakes to avoid

- **Averaging rates equally.** Larger groups contribute more observations to the pooled rate.
- **Reversing the difference.** A higher treatment rate should give a positive statistic.
- **Pooling the numerator.** Replacing both observed rates by their shared estimate erases the difference.
- **Confusing lift with percentage points.** A rise from ten to eleven percent is a ten percent relative increase.