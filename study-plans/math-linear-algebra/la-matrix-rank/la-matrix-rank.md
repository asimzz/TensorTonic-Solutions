# Matrix Rank

The rank of a matrix counts how many independent directions its columns span. A table can have many columns but carry much less independent information. For example, a distance recorded in metres and again in centimetres provides only one direction.

## Dependence and the null space

Consider a matrix $A$ with two rows and three columns.

$$
A=\begin{pmatrix}1&0&1\\0&1&1\end{pmatrix}
$$

The third column is the sum of the first two. The first two are independent, so the rank is 2. The vector $(1,1,-1)^{\mathsf T}$ produces zero when multiplied by $A$. It describes the cancellation between the three columns.

All vectors $x$ satisfying $Ax=0$ form the **null space**. For a matrix with $n$ columns and rank $r$, its dimension is $n-r$. Here that leaves one independent way for the input to change without changing the output.

## Why numerical rank uses a threshold

A singular value measures how strongly the matrix stretches an input direction. In exact arithmetic a stretch of zero indicates a lost direction. In floating-point arithmetic, rounding can leave a tiny positive value instead.

Let $m$ and $n$ be the row and column counts, $\sigma_{\max}$ the largest singular value and $\epsilon$ the spacing between one and the next larger float64 number. The exercise uses the threshold

$$
\tau=\max(m,n)\,\sigma_{\max}\epsilon.
$$

For a two-by-two matrix with largest singular value 1, the threshold is approximately $4.44\times10^{-16}$. A second singular value of $10^{-17}$ falls below it, giving numerical rank 1. This threshold scales with the matrix, so changing units does not ordinarily change which directions survive.

## Common mistakes to avoid

- **Counting nonzero rows** counts dependent rows more than once.
- **Using a fixed decimal cutoff** can erase meaningful directions in a small-scale matrix.
- **Including values equal to the threshold** would count every zero singular value of an all-zero matrix.