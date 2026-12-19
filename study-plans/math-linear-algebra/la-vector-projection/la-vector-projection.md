# Vector Projection

Imagine walking diagonally across a field beside a straight road. How much of your movement took you along the road? The **projection** of your displacement $u$ onto the direction $v$ is the part of that movement parallel to the road.

## Which vector sets the direction?

Both vectors have $n$ coordinates. The nonzero vector $v$ sets the line through the origin. The projection $p$ must lie on that line, so it has the form $p=cv$ for some number $c$.

The rest of the movement is the **residual** $u-p$. It must be perpendicular to the road. Otherwise, some of the movement along the road would still be left in the residual.

Perpendicular vectors have a dot product of zero. Substituting $p=cv$ gives

$$
(u-cv)\cdot v=0.
$$

The dot product distributes over subtraction, so $u\cdot v=c(v\cdot v)$. This explains the scale factor in the projection formula.

$$
p=\frac{u\cdot v}{v\cdot v}\,v
$$

The fraction is a number. Multiplying it by $v$ gives a vector with the same number of coordinates as $u$.

## A diagonal direction

Suppose $u=(4,2)$ and $v=(1,1)$. Points on the line have two equal coordinates. The dot products are $u\cdot v=6$ and $v\cdot v=2$, so the scale factor is 3.

$$
p=(3,3),\qquad u-p=(1,-1)
$$

The residual has dot product $1-1=0$ with $v$. Geometrically, $(3,3)$ is the closest point on the line to $(4,2)$. Moving to any other point on the line would add a parallel displacement to that perpendicular gap, increasing the distance.

## The length of the direction vector

Changing $v$ to $(2,2)$ describes the same road. The scale factor drops from 3 to $1.5$, giving the same projection. This is why the denominator uses the squared length $v\cdot v$. The zero vector cannot define a direction, so the exercise excludes it.

If $u$ points partly against $v$, the scale factor is negative and the projection points the other way along the line. If $u$ is perpendicular to $v$, the projection is the zero vector.

## Common mistakes to avoid

- **Swapping the vectors** changes the line. The result must be parallel to $v$.
- **Returning the scale factor** loses the direction and gives a scalar instead of a vector.
- **Treating every direction as a unit vector** gives the wrong length for a nonzero projection when $v\cdot v$ differs from one.