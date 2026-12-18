# Matrix Determinant

A determinant measures how a square linear transformation changes signed volume. In two dimensions the volume is area. The magnitude gives the scale factor, while the sign records whether the transformation reverses orientation.

## What happens to a unit square

The columns of a two-dimensional matrix $A$ tell us where the two unit coordinate vectors land. They form the sides of a parallelogram.

$$
A=\begin{pmatrix}2&1\\0&3\end{pmatrix}
$$

The first side lies along the horizontal axis with length 2. The second rises by 3, so the area is 6. Its sideways shift of 1 changes the slant without changing the height.

For columns $(a,c)^{\mathsf T}$ and $(b,d)^{\mathsf T}$, the signed area is $ad-bc$. Swapping the columns reverses the orientation and changes the determinant from 6 to $-6$.

## Collapse and invertibility

If both columns lie on one line, the parallelogram has zero area. Different input points then land on the same output point, so there is no unique way to undo the transformation. A square matrix with determinant zero is **singular**.

For an invertible matrix, the inverse undoes the transformation. Their product is the identity, whose determinant is one. The inverse therefore scales volume by the reciprocal factor.

## Larger matrices

For a triangular matrix, the determinant is the product of the diagonal entries. Elimination can turn a general matrix into a triangular one. Adding a multiple of one row to another preserves the determinant, while each row swap reverses its sign.

## Common mistakes to avoid

- **Using the two-dimensional shortcut for larger matrices** leaves out terms.
- **Discarding a negative sign** loses the orientation information.
- **Treating a small determinant as proof of singularity** ignores scale. Shrinking every axis of an invertible transformation also shrinks its determinant.