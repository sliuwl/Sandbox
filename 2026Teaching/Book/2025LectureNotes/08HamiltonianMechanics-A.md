# Hamiltonian Mechanics A

**Source:** [08HamiltonianMechanics-A.pdf](08HamiltonianMechanics-A.pdf), pp. 1–9; p. 10 is blank.

> **Transcription note.** Transcribed by visually reading the handwritten pages. The original language, argument, and examples are retained, with typeset equations and reorganized headings. Substantive corrections and clarifications are marked explicitly. Figures are redrawn with [Python](HamiltonianMechanicsImage/make_figures.py).

## Table of Contents

1. [Phase Space](#1-phase-space)
2. [Hamilton's Equations](#2-hamiltons-equations)
   - [2.1 Changing from Velocity to Momentum](#21-changing-from-velocity-to-momentum)
   - [2.2 The Momentum Equation](#22-the-momentum-equation)
   - [2.3 The Coordinate Equation](#23-the-coordinate-equation)
3. [Derivation from Stationary Action](#3-derivation-from-stationary-action)
   - [3.1 Independent Variations in Phase Space](#31-independent-variations-in-phase-space)
   - [3.2 First Variation of the Action](#32-first-variation-of-the-action)
4. [Meaning of Hamilton's Equations](#4-meaning-of-hamiltons-equations)

---

## 1. Phase Space

*Source: pp. 1–2.*

The main motivation for going from **configuration space (位形空间)** to **phase space (相空间)** is that a point in configuration space only encodes information about positions. To describe the state of the system, we also need to keep track of the momenta.

In the configuration-space formulation of Lagrangian mechanics, we use $q(t)$ as the path and supply its velocity $\dot q(t)$ as additional initial data. In phase space, each point $(q,p)$ corresponds to a specific state of the system. This gives us a geometric understanding of how an initial state evolves with time.

For $N$ degrees of freedom, a phase-space point specifies all $N$ coordinates and all $N$ conjugate momenta:

$$
(q_1,p_1,\ldots,q_N,p_N).
$$

![Different particle configurations and momenta represented by points in phase space, with an incompressible probability-fluid schematic.](HamiltonianMechanicsImage/generated/phase-space-states.png)
**Figure 1:** Each complete microscopic state corresponds to one point in phase space. The sketch on p. 2 also introduces the picture of an “incompressible probability fluid.” The box is schematic: the actual phase space generally has more than three dimensions.

> **Clarification.** The incompressible-fluid description refers to Hamiltonian flow in canonical phase-space coordinates. A probability distribution can change shape while the phase-space volume of a transported region is preserved.

------

## 2. Hamilton's Equations

### 2.1 Changing from Velocity to Momentum

*Source: pp. 2–3.*

We treat $q$ and $p$ as independent variables, putting momenta and positions on an equal footing. The **conjugate momentum (共轭动量)** and the Euler–Lagrange equation give

$$
p=\frac{\partial L}{\partial\dot q},
\qquad
\frac{dp}{dt}=\frac{\partial L}{\partial q}.
$$

We also have the equation

$$
\frac{dq}{dt}=\dot q.
$$

Our goal is to rewrite these two equations so that their right-hand sides depend only on $q$ and $p$. We first solve the momentum definition for the velocity:

$$
\dot q=\dot q(q,p).
$$

> **Clarification.** This step assumes that the momentum–velocity relation is locally invertible. For several coordinates, the velocity Hessian $\partial^2L/\partial\dot q_i\partial\dot q_j$ must be nonsingular. Explicit time dependence is treated in Parts B and C.

Define a new function by substitution:

$$
\widetilde L(q,p)=L\bigl(q,\dot q(q,p)\bigr).
$$

Changing variables changes what is held fixed in partial differentiation. In general,

$$
\left.\frac{\partial\widetilde L}{\partial q}\right|_p
\ne
\left.\frac{\partial L}{\partial q}\right|_{\dot q}.
$$

For example, if

$$
L(q,\dot q)=\frac12m\dot q^2,
\qquad p=m\dot q,
\qquad \dot q=\frac{p}{m},
$$

then

$$
\widetilde L(q,p)=\frac{p^2}{2m}.
$$

Merely replacing the second argument of the original algebraic expression by the symbol $p$ would instead give $\frac12mp^2$, which is not the transformed function.

> **Notation clarification.** The original p. 3 writes this formal replacement as $L(q,p)=\frac12mp^2$. It is an illustration of the difference between substitution and renaming, not a physical Lagrangian expressed in momentum variables. The inequality between the two $q$ derivatives is a general statement; both happen to vanish in this free-particle example.

The chain rule gives

$$
\left.\frac{\partial\widetilde L}{\partial q}\right|_p
=
\left.\frac{\partial L}{\partial q}\right|_{\dot q}
+
\frac{\partial L}{\partial\dot q}
\left.\frac{\partial\dot q(q,p)}{\partial q}\right|_p.
$$

------

### 2.2 The Momentum Equation

*Source: p. 4.*

Using $p=\partial L/\partial\dot q$, we find

$$
\begin{aligned}
\frac{dp}{dt}
&=\left.\frac{\partial L}{\partial q}\right|_{\dot q}\\
&=\left.\frac{\partial\widetilde L}{\partial q}\right|_p
-p\left.\frac{\partial\dot q(q,p)}{\partial q}\right|_p\\
&=\left.\frac{\partial}{\partial q}
\bigl[\widetilde L(q,p)-p\dot q(q,p)\bigr]\right|_p.
\end{aligned}
$$

The last step uses the independence of $q$ and $p$:

$$
\left.\frac{\partial(p\dot q)}{\partial q}\right|_p
=\underbrace{\left.\frac{\partial p}{\partial q}\right|_p}_{0}\dot q
+p\left.\frac{\partial\dot q}{\partial q}\right|_p.
$$

We define the **Hamiltonian (哈密顿量)** by the **Legendre transform (勒让德变换)**

$$
\boxed{H(q,p)=p\dot q(q,p)-\widetilde L(q,p).}
$$

Thus

$$
\boxed{\frac{dp}{dt}=-\frac{\partial H}{\partial q}.}
$$

------

### 2.3 The Coordinate Equation

*Source: pp. 4–5.*

We now reformulate $dq/dt=\dot q$. Differentiating $\widetilde L$ with respect to $p$ gives

$$
\begin{aligned}
\left.\frac{\partial\widetilde L}{\partial p}\right|_q
&=\frac{\partial L}{\partial q}
\underbrace{\left.\frac{\partial q}{\partial p}\right|_q}_{0}
+\frac{\partial L}{\partial\dot q}
\left.\frac{\partial\dot q(q,p)}{\partial p}\right|_q\\
&=p\frac{\partial\dot q}{\partial p}\\
&=\frac{\partial}{\partial p}(p\dot q)-\dot q.
\end{aligned}
$$

Consequently,

$$
\dot q=\frac{\partial}{\partial p}
\bigl[p\dot q(q,p)-\widetilde L(q,p)\bigr]
=\frac{\partial H}{\partial p}.
$$

> **Transcription correction (p. 5).** The first term in the handwritten chain rule has $\partial L/\partial p$; it should be $\partial L/\partial q$ multiplying $\partial q/\partial p$. That term vanishes either way in the intended calculation.

The two **Hamilton equations (哈密顿正则方程)** are

$$
\boxed{
\frac{dq}{dt}=\frac{\partial H}{\partial p},
\qquad
\frac{dp}{dt}=-\frac{\partial H}{\partial q}.
}
$$

For multiple coordinates,

$$
H(\boldsymbol q,\boldsymbol p)
=\sum_{i=1}^N p_i\dot q_i-L,
$$

with every $\dot q_i$ eliminated in favor of $(\boldsymbol q,\boldsymbol p)$, and

$$
\boxed{
\frac{dq_i}{dt}=\frac{\partial H}{\partial p_i},
\qquad
\frac{dp_i}{dt}=-\frac{\partial H}{\partial q_i},
\quad i=1,\ldots,N.
}
$$

The two equations have a strikingly symmetric form, apart from the minus sign.

------

## 3. Derivation from Stationary Action

### 3.1 Independent Variations in Phase Space

*Source: p. 6.*

Using $L=p\dot q-H$, we write the action in phase-space form:

$$
S[q,p]=\int_{t_i}^{t_f}\bigl[p\dot q-H(q,p)\bigr],dt.
$$

We seek a path $\{q(t),p(t)\}$ for which the action is stationary. Vary the two functions independently:

$$
q(t)\longrightarrow q(t)+\epsilon(t),
\qquad
p(t)\longrightarrow p(t)+\widetilde\epsilon(t).
$$

![Original and varied phase-space paths plotted with time as the third coordinate.](HamiltonianMechanicsImage/generated/action-variation.png)
**Figure 2:** The original path and a nearby varied path in $(t,q,p)$ space, redrawn from p. 6. For illustration both paths share their endpoints.

> **Clarification.** The derivation requires fixed coordinate endpoints, $\epsilon(t_i)=\epsilon(t_f)=0$. Fixing the momentum endpoints is unnecessary. The handwritten wording “minimizes” on pp. 6 and 8 is replaced by “makes stationary”: $\delta S=0$ alone does not establish a minimum.

------

### 3.2 First Variation of the Action

*Source: pp. 7–8.*

The varied action is

$$
S'=\int_{t_i}^{t_f}
\left[(p+\widetilde\epsilon)(\dot q+\dot\epsilon)
-H(q+\epsilon,p+\widetilde\epsilon)\right]dt.
$$

Taylor expanding the Hamiltonian,

$$
H(q+\epsilon,p+\widetilde\epsilon)
=H(q,p)+\frac{\partial H}{\partial q}\epsilon
+\frac{\partial H}{\partial p}\widetilde\epsilon
+O(\epsilon^2,\epsilon\widetilde\epsilon,\widetilde\epsilon^2).
$$

The product $\widetilde\epsilon\dot\epsilon$ is also second order. The terms linear in the variations give

$$
\delta S=\int_{t_i}^{t_f}
\left[
\widetilde\epsilon\left(\dot q-\frac{\partial H}{\partial p}\right)
+p\dot\epsilon-\epsilon\frac{\partial H}{\partial q}
\right]dt.
$$

Integrate the $p\dot\epsilon$ term by parts:

$$
\int_{t_i}^{t_f}p\dot\epsilon\,dt
=\left.p\epsilon\right|_{t_i}^{t_f}
-\int_{t_i}^{t_f}\dot p\,\epsilon\,dt
=-\int_{t_i}^{t_f}\dot p\,\epsilon\,dt.
$$

Therefore

$$
\delta S=\int_{t_i}^{t_f}
\left[
\widetilde\epsilon\left(\dot q-\frac{\partial H}{\partial p}\right)
-\epsilon\left(\dot p+\frac{\partial H}{\partial q}\right)
\right]dt.
$$

Because $\epsilon$ and $\widetilde\epsilon$ are independent arbitrary variations in the interior of the interval, their coefficients must vanish:

$$
\boxed{
\dot q=\frac{\partial H}{\partial p},
\qquad
\dot p=-\frac{\partial H}{\partial q}.
}
$$

A path satisfying these equations makes the action stationary and describes the evolution of the system.

![Two equivalent routes from the Lagrangian action to Hamilton equations: change variables before or after variation.](HamiltonianMechanicsImage/generated/variational-routes.png)
**Figure 3:** The diagram on p. 8 compares varying the configuration-space action with varying the phase-space action. The horizontal arrows replace velocities by conjugate momenta through the Legendre transform.

------

## 4. Meaning of Hamilton's Equations

*Source: p. 9.*

Consider

$$
L=\frac12m\dot q^2-V(q).
$$

Then

$$
p=\frac{\partial L}{\partial\dot q}=m\dot q,
\qquad
\dot q=\frac{p}{m}.
$$

The Hamiltonian is

$$
\begin{aligned}
H
&=p\dot q-L\bigl(q,\dot q(q,p)\bigr)\\
&=p\frac{p}{m}-\frac12m\left(\frac{p}{m}\right)^2+V(q)\\
&=\frac{p^2}{2m}+V(q).
\end{aligned}
$$

For this system it is the total mechanical energy:

$$
\boxed{H=T+V=E.}
$$

Hamilton's equations become

$$
\boxed{
\frac{dp}{dt}=-\frac{dV}{dq},
\qquad
\frac{dq}{dt}=\frac{p}{m}.
}
$$

The first says that the rate of change of momentum equals the force. The second says that the rate of change of position is the velocity, equal here to momentum divided by mass.

> **Transcription correction (p. 9).** The handwritten explanation of the second equation says “equals momentum”; the equation itself correctly includes $1/m$. The statement that $H$ is the total energy applies to the present Lagrangian. [Part B](09HamiltonianMechanics-B.md) examines moving constraints for which $H\ne E$.
