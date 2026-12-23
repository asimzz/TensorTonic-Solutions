# Percentiles / Quantiles

A **percentile** describes a position in ordered data. The median sits halfway through the observations, while the 90th percentile is closer to the largest values. With small samples, the chosen convention matters because the requested position can fall between observations.

## Finding a position between two observations

Label the sorted observations $x_0,\ldots,x_{n-1}$, where $n$ is the sample size. The first and last positions are separated by $n-1$ intervals. Under **linear interpolation**, the position for percentile $p$ is

$$
h=\frac{p}{100}(n-1).
$$

For $4,8,18,30$, the 40th percentile lies at $0.4\times3=1.2$. Position $1$ holds $8$, and position $2$ holds $18$. Moving one fifth of the way across that gap gives $8+0.2(18-8)=10$.

If $h$ falls strictly between positions $k$ and $k+1$, the fractional distance is $f=h-k$ and

$$
P_p=x_k+f(x_{k+1}-x_k).
$$

An exact position already identifies the value. This matters at the 100th percentile, where there is no next observation. A single observation occupies both endpoints, so every percentile has the same value.

## Percentiles, quantiles and ranks

A quantile uses a fraction instead of a percentage. The $0.4$ quantile and the 40th percentile describe the same position. A percentile rank asks the reverse question, how much of the sample falls below a particular value. In the example two of four observations fall below $10$, even though $10$ was the interpolated 40th percentile. Ties and small samples make the distinction particularly visible.

## The spread of the middle half

The first and third quartiles are $Q_1=P_{25}$ and $Q_3=P_{75}$. For the four values above, $Q_1=7$ and $Q_3=21$. Their difference, the **interquartile range**, is $14$.

A common box plot rule flags values below $Q_1-1.5\,\mathrm{IQR}$ or above $Q_3+1.5\,\mathrm{IQR}$. These are candidates for investigation. A long wait time, for instance, may be unusual and still genuine. When both quartiles coincide, the IQR is zero and cannot serve as a divisor for scaling.

## Common mistakes to avoid

- **Counting observations instead of gaps.** The largest observation sits at position $n-1$, so using $n$ puts the 100th percentile beyond the sample.
- **Rounding the position.** Picking the nearest observation discards the fraction of the gap that determines the interpolated value.
- **Sorting the requests.** Returning percentiles in increasing order can pair each answer with the wrong level.
- **Looking for a second endpoint at the maximum.** The last observation already gives the 100th percentile, even in a sample of one.