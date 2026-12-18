# Solve Linear System

A linear system describes several constraints on the same unknowns. Each row gives one equation. A solution must satisfy every row with the same values of the unknowns.

## Two ways to read a system

Suppose two types of tickets were sold. There were 8 tickets in total, priced at 2 and 5 credits, and the takings were 28 credits. With ticket counts $x_1$ and $x_2$, the observations give

$$
x_1+x_2=8
$$

$$
2x_1+5x_2=28.
$$

The two lines meet at $(4,4)$. The column view explains the same result differently. Each ticket of the first type contributes $(1,2)$ to the totals, and each of the second contributes $(1,5)$. Four copies of each column add up to $(8,28)$.

## When a unique answer exists

In $Ax=b$, the columns of $A$ describe all the contributions available. Their linear combinations form the **column space**. An exact solution exists when $b$ lies in that space.

If both ticket types cost 2 credits, the columns become identical. Eight tickets must then bring in 16 credits. A total of 28 is impossible, while a total of 16 leaves the split undetermined. An invertible square matrix rules out both problems because its columns are independent and span the entire output space.

## Solving for one observation

The identity $x=A^{-1}b$ describes the answer. Constructing the whole inverse would find how to undo the transformation for every possible input direction. A direct solve only needs to handle the given totals. The residual $b-Ax$ measures the discrepancy in each equation.

## Common mistakes to avoid

- **Counting equations alone.** Two equations may carry the same information.
- **Expecting exact zeros.** Floating-point arithmetic can leave tiny residuals even for a well-conditioned system.