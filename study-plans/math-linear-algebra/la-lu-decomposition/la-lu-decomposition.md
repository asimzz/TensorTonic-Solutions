# LU Decomposition

Elimination simplifies a system by subtracting multiples of earlier equations from later ones. An LU factorization keeps a record of those operations so the same work can be reused when the right-hand side changes.

## Where the two factors come from

Consider the matrix

$$
A=\begin{pmatrix}3&2\\6&7\end{pmatrix}.
$$

The first pivot is 3. The lower entry in its column is 6, so subtracting twice the first row from the second leaves $(0,3)$. The resulting upper triangular matrix is

$$
U=\begin{pmatrix}3&2\\0&3\end{pmatrix}.
$$

What would recover the original second row? Adding twice the first row back gives $(6,7)$. The lower triangular factor records that multiplier with a positive sign in this example.

$$
L=\begin{pmatrix}1&0\\2&1\end{pmatrix}
$$

Each row of $LU$ combines rows of $U$. The ones on the diagonal preserve each row's own contribution. Fixing those ones also removes the freedom to move scale between the two factors.

## Why the pivot matters

A pivot is the diagonal entry available after earlier eliminations. Here the second pivot is 3, even though the original bottom-right entry was 7. A zero pivot can prevent elimination in the current row order, even for an invertible matrix.

A **leading principal minor** is the determinant of a square block taken from the top left. The nonzero minors guaranteed here ensure that all pivots are nonzero without row swaps. For the example, the minors are 3 and 9, matching the successive products of pivots.

## Reusing the factors

For $Ax=b$, the intermediate quantity $y=Ux$ satisfies $Ly=b$. Lower triangular equations expose the first unknown immediately. Upper triangular equations expose the last one. Both systems are therefore inexpensive to solve for each new $b$.

## Common mistakes to avoid

- **Using the subtraction sign in the reconstruction.** The multiplier in $L$ reverses an elimination.
- **Changing the row order.** Swapping rows changes which matrix the two factors reconstruct.