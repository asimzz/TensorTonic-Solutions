# Implement Cosine Similarity

Two documents can use words in similar proportions even when one is much longer. **Cosine similarity** compares the directions of their feature vectors while removing the effect of their lengths.

## How length affects the dot product

For two nonzero vectors $a$ and $b$, let $\theta$ be the angle between them. Their dot product depends on both lengths and the angle.

$$
a\cdot b=\lVert a\rVert_2\lVert b\rVert_2\cos\theta
$$

Here $\lVert a\rVert_2$ is the Euclidean length of $a$. Dividing by both lengths leaves a number between $-1$ and $1$.

| Relationship | Similarity |
| --- | --- |
| Same direction | 1 |
| Perpendicular directions | 0 |
| Opposite directions | -1 |

## A change in magnitude alone

Take $a=(3,4)$ and $b=(6,8)$. Their lengths are 5 and 10. The dot product is 50, so the similarity is $50/(5\cdot10)=1$. The vectors are five units apart in Euclidean distance, yet they point in exactly the same direction.

Changing $b$ to $(-6,-8)$ preserves its length and reverses its direction. The dot product becomes $-50$ and the similarity becomes $-1$.

## A vector with no direction

An empty document might have a feature vector of all zeros. Its length is zero, so the angle formula is undefined. This exercise assigns a score of zero whenever either input is the zero vector. That convention gives a usable score without implying that an empty document has a direction.

## Common mistakes to avoid

- **Scaling by only one length** leaves the score dependent on the other vector's magnitude.
- **Taking the absolute value** makes opposite directions indistinguishable from matching ones.
- **Confusing similarity with distance** reverses the interpretation of a high score.