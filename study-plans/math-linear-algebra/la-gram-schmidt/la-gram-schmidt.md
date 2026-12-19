# Gram-Schmidt Orthogonalization

Two measurements can describe overlapping directions. Gram-Schmidt separates the contribution of each new direction from what the previous ones already explain. The resulting **orthonormal basis** spans the same space as the original vectors, with perpendicular rows of length one.

## Each row contributes a direction

The input has $k$ rows and $n$ columns. Each row $v_i$ is a vector with $n$ coordinates. For instance, two rows with three entries each describe two vectors in three-dimensional space. The result still has two rows and three columns.

The first basis row $q_1$ points along $v_1$. Dividing by its length changes its scale while preserving its direction. Every later row has a part that lies in the span of earlier rows and a part perpendicular to that span. Only the perpendicular part adds a new direction.

This makes the order meaningful. Swapping the first two inputs preserves the final span but can change the basis itself.

## What remains after a projection?

Let $r$ be the part of the current row that remains, called the **residual**. For an earlier unit row $q_j$, the number $r\cdot q_j$ measures how far $r$ points along that direction. Removing the corresponding vector leaves

$$
r_{\mathrm{new}}=r-(r\cdot q_j)q_j.
$$

Taking the dot product of this expression with $q_j$ gives zero because $q_j\cdot q_j=1$. The subtraction also preserves perpendicularity to earlier basis rows, since they are perpendicular to $q_j$.

In **modified Gram-Schmidt**, each projection uses the residual left by the preceding subtraction. The classical method computes the coefficients from the original row. They agree in exact arithmetic, but the modified method usually loses less orthogonality when rounding errors accumulate.

## A row that overlaps two earlier directions

Suppose the first two basis rows are $q_1=(1,0,0)$ and $q_2=(0,1,0)$. The third input row is $v_3=(2,-1,2)$. Its initial residual is the whole row.

| Direction removed | Signed component | Remaining row |
| --- | --- | --- |
| First basis row | 2 | (0, -1, 2) |
| Second basis row | -1 | (0, 0, 2) |

The negative component matters. Subtracting the vector $(0,-1,0)$ clears the second coordinate. The final residual has length 2, so its unit direction is $q_3=(0,0,1)$.

If the third row had been $(2,-1,0)$, nothing would remain. That row would already belong to the span of the first two. Linear independence rules out a zero residual in exact arithmetic.

## How to check the whole basis

Let $Q$ be the matrix of output rows. Each entry of $QQ^{\mathsf T}$ is a dot product between two rows. The diagonal measures squared lengths and the other entries measure overlap. With $I_k$ denoting the identity matrix of size $k$, the check is

$$
QQ^{\mathsf T}=I_k.
$$

For a rectangular input, $Q^{\mathsf T}Q$ has a different size. This distinction matters when you later encounter QR decomposition, where the basis vectors are columns.

## When directions nearly coincide

If two directions are almost parallel, removing the shared part leaves a very short residual. Even a tiny rounding error along the first direction can become visible when that residual is scaled to unit length. Checking the overlap again before normalization helps preserve the right angle.

## Common mistakes to avoid

- **Treating columns as input vectors** changes which directions are being orthogonalized.
- **Reusing the original row** for each coefficient misses the residual updates that distinguish the modified method.
- **Ignoring the sign of a projection** can increase the overlap you meant to remove.
- **Normalizing by the original length** can leave the new basis row shorter than one.