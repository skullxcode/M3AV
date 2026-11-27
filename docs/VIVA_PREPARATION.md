# Viva Preparation Guide

This guide prepares the presenter to explain every mathematical idea, derivation, visual representation, and implementation detail from the animation independently. All notation matches the video and `math_core.py` for $f(x, y) = x^2 + 2y^2$.

---

## 1. What is a function of two variables?
A function of two variables takes an **ordered pair** of real numbers $(x, y)$ as its **input** and assigns exactly one real-number **output** (a scalar) $z = f(x, y)$. In this video, $f(x, y) = x^2 + 2y^2$, whose domain is all of $\mathbb{R}^2$ and whose range is $[0, \infty)$.

## 2. What does the graph of $z = f(x, y)$ represent?
The graph is the set of all 3D points $(x, y, z)$ satisfying $z = f(x, y)$. Geometrically, each $(x, y)$ sits on the flat input plane and $z$ gives the **height** directly above it, creating a smooth bowl-shaped surface (an elliptic paraboloid). For example, input $(1, 1)$ produces height $3$, so $(1, 1, 3)$ lies on the 3D surface.

## 3. What is a partial derivative?
A partial derivative is the instantaneous rate of change of a multivariable function with respect to one input variable while all other inputs are held constant. Visually, at $(1, 1, 3)$, $f_x(1, 1) = 2$ is the slope of the tangent line along the $x$-slice ($y=1$), and $f_y(1, 1) = 4$ is the slope along the $y$-slice ($x=1$).

## 4. Why do we hold one variable constant?
Holding one variable constant intersects the 3D surface with a vertical plane, turning it into a one-dimensional curve (a cross-section). That reduces the problem to ordinary single-variable differentiation, letting us isolate how $x$ alone or $y$ alone changes the height before combining both effects.

## 5. What is the gradient?
For a differentiable function $f(x, y)$, the gradient $\nabla f(x, y)$ is the two-dimensional vector formed by placing its two first-order partial derivatives into an ordered pair:
$$\nabla f(x, y) = \left(\frac{\partial f}{\partial x}, \frac{\partial f}{\partial y}\right) = (2x, 4y)$$
At $(1, 1)$, $\nabla f(1, 1) = (2, 4)$.

## 6. What does each component of the gradient represent?
The first component $f_x(x, y) = 2x$ gives the instantaneous rate of height change when moving purely in the positive $x$-direction (East). The second component $f_y(x, y) = 4y$ gives the instantaneous rate of height change when moving purely in the positive $y$-direction (North). At $(1, 1)$, height rises twice as fast per unit step in the $y$-direction ($4$) as in the $x$-direction ($2$).

## 7. What is a unit vector, and why do we use one?
A unit vector is a vector of length (magnitude) exactly $1$, such as $\mathbf{u} = (\cos\theta, \sin\theta)$. Using a unit vector removes arbitrary step size so we compare pure directions fairly per unit distance in the input plane.

## 8. What is a directional derivative?
The directional derivative $D_{\mathbf{u}} f$ is the instantaneous rate at which $f$ changes at a point when moving in the unit direction $\mathbf{u}$. For differentiable $f$, it is computed by the dot product $D_{\mathbf{u}} f = \nabla f \cdot \mathbf{u}$.

## 9. What is the dot product?
In two dimensions, the dot product of $\mathbf{a} = (a_1, a_2)$ and $\mathbf{b} = (b_1, b_2)$ is the scalar $a_1 b_1 + a_2 b_2$. Equivalently, geometrically it equals $|\mathbf{a}|\,|\mathbf{b}|\cos\phi$, where $\phi$ is the angle between the two vectors.

## 10. Why does the gradient point in the direction of steepest increase?
Because $|\mathbf{u}| = 1$, the geometric dot product simplifies the directional derivative to:
$$D_{\mathbf{u}} f = |\nabla f|\,|\mathbf{u}|\cos\phi = |\nabla f|\cos\phi$$
Since $\cos\phi \le 1$ for every angle $\phi$ and reaches its maximum value $1$ precisely when $\phi = 0^\circ$, $D_{\mathbf{u}} f$ is maximized when $\mathbf{u}$ points in the exact same direction as $\nabla f$ (assuming $\nabla f \ne \mathbf{0}$). The maximum rate is $|\nabla f|$ (here $\sqrt{20} = 2\sqrt{5} \approx 4.472$), achieved along the normalized gradient $\mathbf{u}_{\max} = (1/\sqrt{5}, 2/\sqrt{5}) \approx (0.447, 0.894)$.

## 11. Why is the gradient perpendicular to a level curve?
Along a level curve $f(x, y) = c$, the output height stays constant, so moving instantaneously along the curve's tangent direction $\mathbf{v}$ gives zero rate of change: $D_{\mathbf{v}/|\mathbf{v}|} f = 0$, which means $\nabla f \cdot \mathbf{v} = 0$. A zero dot product between two nonzero vectors proves they meet at a $90^\circ$ right angle. At $(1, 1)$ on $x^2 + 2y^2 = 3$, $\nabla f(1, 1) = (2, 4)$ and tangent $\mathbf{v} = (2, -1)$ satisfy $(2, 4) \cdot (2, -1) = 4 - 4 = 0$.

## 12. What does a zero gradient mean in this particular example?
At the origin $(0, 0)$, $\nabla f(0, 0) = (0, 0)$. The zero vector has zero length and no unique direction, and every first-order directional derivative at $(0, 0)$ is zero. Because $f(x, y) = x^2 + 2y^2 \ge 0$ for all $(x, y)$ and equals $0$ only at $(0, 0)$, the origin is the unique global minimum of this function.

## 13. Why does a zero gradient not always imply a minimum?
A zero gradient only tells us that the first-order rate of change is zero in every direction (a critical point where the tangent plane is horizontal). That also occurs at a local maximum (like $-x^2 - 2y^2$ at the origin) or a saddle point (like $x^2 - y^2$ at the origin, which rises along $x$ and falls along $y$). You must inspect the function globally or use second-derivative tests to classify a critical point.

## 14. What is the difference between a gradient vector and a 3D surface-normal vector?
The gradient $\nabla f(x, y) = (f_x, f_y)$ lives in the **2D input ($xy$) plane** and tells you which horizontal compass direction makes height rise fastest. A 3D surface-normal vector lives in **3D $(x, y, z)$ space** and sticks out perpendicular to the tilted tangent plane of the surface $z = f(x, y)$ (for example, $(f_x, f_y, -1)$ or $(-f_x, -f_y, 1)$).

## 15. How is the visual accuracy verified in the code?
All math lives in `math_core.py` (separate from rendering layout), verified by 16 automated tests in `tests/test_math.py`. Manim maps mathematical $(x, y, z)$ values into scene space via `axes.c2p(...)`, parameterizes contours explicitly with $x = \sqrt{c}\cos t, y = \sqrt{c/2}\sin t$, and renders arrows from mathematical coordinates rather than screen-space pixel guesses.
