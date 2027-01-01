# Matrix Transpose

A class gradebook might have one row per student and one column per subject. To compare students within a subject, it can be useful to put subjects on the rows. A **transpose** exchanges these roles while keeping each grade attached to the same student and subject.

## A rectangular table changes shape

Let the two rows of $A$ contain three grades each. The transpose $B=A^{\mathsf T}$ has three rows with two entries each.

$$
A=\begin{pmatrix}8&6&9\\7&5&4\end{pmatrix}
$$

$$
B=\begin{pmatrix}8&7\\6&5\\9&4\end{pmatrix}
$$

The grade 9 moves from row one, column three to row three, column one. Reading the first row of $A$ down the first column of $B$ gives the same sequence.

For an $m\times n$ matrix, exchanging the axes gives shape $n\times m$. The number of entries stays $mn$. Transposing twice returns every entry to its starting position.

## Why a square example can be misleading

A square matrix keeps its shape when transposed. A **symmetric** matrix also keeps its values at every position because entries on opposite sides of the diagonal match. The identity matrix is one example. Testing only on such matrices would make an unchanged copy look correct.

## Common mistakes to avoid

- **Reversing a row** changes the order within that row. The transpose preserves this order down a column.
- **Reshaping the same flat sequence** can give the right dimensions while putting grades under the wrong student.