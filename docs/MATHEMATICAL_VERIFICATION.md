# Mathematical Verification

This document verifies every formula, numerical evaluation, comparison rate, level curve, and geometric claim used in the animation for:

$$f(x, y) = x^2 + 2y^2$$

All calculations are also checked automatically by `tests/test_math.py` against `math_core.py` (16 pytest assertions using `1e-10` tolerance).

---

## 1. Domain, Range, and Sample Point

- **Function:** $f(x, y) = x^2 + 2y^2$.
- **Domain:** Every ordered pair $(x, y) \in \mathbb{R}^2$ is valid because squaring and adding real numbers is always defined.
- **Range:** Since $x^2 \ge 0$ and $2y^2 \ge 0$ for all real $x, y$, we have $f(x, y) \ge 0$, with $f(0, 0) = 0$. As $|x|$ or $|y|$ grows arbitrarily large, $f(x, y)$ takes all nonnegative real values $[0, \infty)$.
- **Visible animation window:** The main 3D plots display the surface patch $x, y \in [-1.75, 1.75]$ inside $[-2, 2]$ axes (clipped cleanly inside the 16:9 frame), which is only the plotted viewing window and not the full mathematical domain $\mathbb{R}^2$.
- **Sample input location:** $P = (1, 1)$ in the $xy$-plane.
- **Height at $(1, 1)$:**
  $$f(1, 1) = 1^2 + 2(1)^2 = 1 + 2 = 3$$
- **Corresponding 3D surface point:** $(1, 1, 3)$.

---

## 2. Partial Derivatives

### With respect to $x$ ($y$ held constant)
Fix $y = y_0$ and treat $f(x, y_0) = x^2 + 2y_0^2$ as a single-variable function of $x$. The derivative of the constant term $2y_0^2$ is $0$:
$$\frac{\partial f}{\partial x}(x, y) = f_x(x, y) = 2x$$

At the slice $y = 1$:
$$f(x, 1) = x^2 + 2 \implies \frac{d}{dx}(x^2 + 2) = 2x \implies f_x(1, 1) = 2(1) = 2$$

### With respect to $y$ ($x$ held constant)
Fix $x = x_0$ and treat $f(x_0, y) = x_0^2 + 2y^2$ as a single-variable function of $y$. The derivative of the constant term $x_0^2$ is $0$:
$$\frac{\partial f}{\partial y}(x, y) = f_y(x, y) = 4y$$

At the slice $x = 1$:
$$f(1, y) = 1 + 2y^2 \implies \frac{d}{dy}(1 + 2y^2) = 4y \implies f_y(1, 1) = 4(1) = 4$$

---

## 3. Gradient Vector, Magnitude, and Normalized Direction

- **General gradient vector field:**
  $$\nabla f(x, y) = \left(\frac{\partial f}{\partial x}, \frac{\partial f}{\partial y}\right) = (2x, 4y)$$
- **Gradient at $(1, 1)$:**
  $$\nabla f(1, 1) = (2, 4)$$
  *(Note: $\nabla f(1, 1) = (2, 4)$ is a 2D vector in the input $xy$-plane, not a 3D surface-normal vector.)*
- **Magnitude (length) at $(1, 1)$:**
  $$|\nabla f(1, 1)| = \sqrt{2^2 + 4^2} = \sqrt{4 + 16} = \sqrt{20} = 2\sqrt{5} \approx 4.472136$$
- **Normalized gradient (unit vector in the gradient direction):**
  $$\mathbf{u}_{\max} = \frac{\nabla f(1, 1)}{|\nabla f(1, 1)|} = \frac{(2, 4)}{2\sqrt{5}} = \left(\frac{1}{\sqrt{5}}, \frac{2}{\sqrt{5}}\right) \approx (0.447214, 0.894427) \approx (0.447, 0.894)$$
- **Unit-length check:**
  $$|\mathbf{u}_{\max}| = \sqrt{\left(\frac{1}{\sqrt{5}}\right)^2 + \left(\frac{2}{\sqrt{5}}\right)^2} = \sqrt{\frac{1}{5} + \frac{4}{5}} = \sqrt{1} = 1$$

---

## 4. Directional Derivative & Steepest-Ascent Proof

Let $\mathbf{u} = (\cos\theta, \sin\theta)$ be any unit direction vector ($|\mathbf{u}| = \sqrt{\cos^2\theta + \sin^2\theta} = 1$). Because $f(x, y) = x^2 + 2y^2$ is differentiable everywhere, zooming in locally approximates the surface by its tangent plane ($dz \approx f_x\,dx + f_y\,dy$). Along a unit-speed path $(dx, dy) = (\cos\theta\,ds, \sin\theta\,ds)$, dividing by $ds$ yields the directional derivative:
$$D_{\mathbf{u}} f = \frac{dz}{ds} = f_x\cos\theta + f_y\sin\theta = \nabla f \cdot \mathbf{u}$$

Using the geometric form of the dot product $\mathbf{a} \cdot \mathbf{b} = |\mathbf{a}|\,|\mathbf{b}|\cos\phi$, where $\phi$ is the angle between $\nabla f$ and $\mathbf{u}$:
$$D_{\mathbf{u}} f = |\nabla f|\,|\mathbf{u}|\cos\phi = |\nabla f|\cos\phi \quad (\text{since } |\mathbf{u}| = 1)$$

Because $-1 \le \cos\phi \le 1$ for every real angle $\phi$:
- Maximum at $\phi = 0^\circ$ ($\cos 0^\circ = 1$, i.e., $\mathbf{u} = \mathbf{u}_{\max} = \nabla f / |\nabla f|$ when $\nabla f \ne \mathbf{0}$): $\max_{|\mathbf{u}|=1} D_{\mathbf{u}}f = |\nabla f|$.
- Zero instantaneous rate at $\phi = 90^\circ$ ($\cos 90^\circ = 0$): $D_{\mathbf{u}}f = 0$.
- Minimum (steepest instantaneous decrease) at $\phi = 180^\circ$ ($\cos 180^\circ = -1$, i.e., $\mathbf{u} = -\mathbf{u}_{\max}$): $\min_{|\mathbf{u}|=1} D_{\mathbf{u}}f = -|\nabla f|$.

### Numerical Comparisons at $P = (1, 1)$

| Direction | Unit vector $\mathbf{u}$ | Calculation $\nabla f(1,1)\cdot\mathbf{u}$ | Exact rate | Decimal approx |
|---|---|---|---:|---:|
| Positive $x$ (East) | $(1, 0)$ | $2(1) + 4(0)$ | $2$ | `2.000` |
| Positive $y$ (North) | $(0, 1)$ | $2(0) + 4(1)$ | $4$ | `4.000` |
| Gradient direction | $\left(\frac{1}{\sqrt{5}}, \frac{2}{\sqrt{5}}\right)$ | $\frac{2}{\sqrt{5}} + \frac{8}{\sqrt{5}} = \frac{10}{\sqrt{5}}$ | $2\sqrt{5} = \sqrt{20}$ | `4.472` |
| Opposite gradient | $\left(-\frac{1}{\sqrt{5}}, -\frac{2}{\sqrt{5}}\right)$ | $-\frac{2}{\sqrt{5}} - \frac{8}{\sqrt{5}}$ | $-2\sqrt{5} = -\sqrt{20}$ | `-4.472` |
| Orthogonal tangent | $\left(\frac{2}{\sqrt{5}}, -\frac{1}{\sqrt{5}}\right)$ | $\frac{4}{\sqrt{5}} - \frac{4}{\sqrt{5}}$ | $0$ | `0.000` |

Notice that $4.472 > 4 > 2$, confirming the gradient direction beats moving purely along $x$ or purely along $y$.

---

## 5. Level Curves and Perpendicularity Verification

A level curve (contour) for constant height $c > 0$ satisfies:
$$x^2 + 2y^2 = c \iff \frac{x^2}{(\sqrt{c})^2} + \frac{y^2}{(\sqrt{c/2})^2} = 1$$

This is an ellipse with semi-axes $\sqrt{c}$ along $x$ and $\sqrt{c/2}$ along $y$, parameterized accurately by:
$$x(t) = \sqrt{c}\cos t, \qquad y(t) = \sqrt{\frac{c}{2}}\sin t, \qquad t \in [0, 2\pi]$$

- **Contours rendered:** $c \in \{1, 2, 3, 5, 8\}$.
- **Contour through $(1, 1)$:** $f(1, 1) = 1^2 + 2(1)^2 = 3$, so $c = 3$ passes exactly through $(1, 1)$ at parameter $t_0 = \operatorname{atan2}(\sqrt{2}, 1)$.
- **Tangent direction check at $(1, 1)$:**
  Differentiating the $c = 3$ parameterization gives:
  $$(x'(t_0), y'(t_0)) = \left(-\sqrt{3}\sin t_0, \sqrt{\frac{3}{2}}\cos t_0\right) = \left(-\sqrt{2}, \frac{1}{\sqrt{2}}\right) = -\frac{1}{\sqrt{2}}(2, -1)$$
  Hence $\mathbf{v} = (2, -1)$ is an exact tangent vector to the ellipse $x^2 + 2y^2 = 3$ at $(1, 1)$.
- **Orthogonality check:**
  $$\nabla f(1, 1) \cdot (2, -1) = (2, 4) \cdot (2, -1) = 2(2) + 4(-1) = 4 - 4 = 0$$
  Because the dot product is $0$ and both vectors are nonzero, the angle between $\nabla f(1, 1)$ and the tangent direction $(2, -1)$ is $90^\circ$. Thus $\nabla f(1, 1)$ is perpendicular (orthogonal) to the level curve $c = 3$ at $(1, 1)$.

---

## 6. Critical Point at the Origin

- $\nabla f(0, 0) = (2\cdot 0, 4\cdot 0) = (0, 0)$.
- The zero vector $(0, 0)$ has magnitude $0$ and no unique direction.
- Every first-order directional derivative at $(0, 0)$ is $D_{\mathbf{u}} f(0, 0) = (0, 0) \cdot \mathbf{u} = 0$.
- For this specific function, $f(x, y) = x^2 + 2y^2 \ge 0 = f(0, 0)$ for all $(x, y) \in \mathbb{R}^2$ with equality only at $(0, 0)$, so $(0, 0)$ is the unique **global minimum**.
- **Caveat:** A zero gradient alone does *not* prove a minimum for arbitrary functions (a zero gradient can also occur at a local maximum or a saddle point).
