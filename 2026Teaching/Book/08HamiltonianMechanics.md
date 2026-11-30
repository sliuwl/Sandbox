# Hamiltonian Mechanics

## Table of Contents

1. [From Configuration Space to Phase Space](#1-from-configuration-space-to-phase-space)
   - [1.1 A Configuration Is Not a Complete State](#11-a-configuration-is-not-a-complete-state)
   - [1.2 Canonical Momentum and Mechanical Momentum](#12-canonical-momentum-and-mechanical-momentum)
2. [The Legendre Transform](#2-the-legendre-transform)
   - [2.1 Replacing Velocities by Momenta](#21-replacing-velocities-by-momenta)
   - [2.2 Why Substitution Alone Is Not the Legendre Transform](#22-why-substitution-alone-is-not-the-legendre-transform)
3. [Hamilton's Equations](#3-hamiltons-equations)
   - [3.1 Derivation for One Degree of Freedom](#31-derivation-for-one-degree-of-freedom)
   - [3.2 Several Coordinates and Explicit Time Dependence](#32-several-coordinates-and-explicit-time-dependence)
   - [3.3 What the Hamiltonian Formulation Adds](#33-what-the-hamiltonian-formulation-adds)
4. [Stationary Action in Phase Space](#4-stationary-action-in-phase-space)
   - [4.1 Independent Variations and Endpoint Conditions](#41-independent-variations-and-endpoint-conditions)
   - [4.2 Derivation by Integration by Parts](#42-derivation-by-integration-by-parts)
5. [The Hamiltonian, Energy, and Time Dependence](#5-the-hamiltonian-energy-and-time-dependence)
   - [5.1 When Is the Hamiltonian Conserved?](#51-when-is-the-hamiltonian-conserved)
   - [5.2 When Does the Hamiltonian Equal Mechanical Energy?](#52-when-does-the-hamiltonian-equal-mechanical-energy)
6. [Cyclic Coordinates and Reduction](#6-cyclic-coordinates-and-reduction)
7. [Poisson Brackets and Observables](#7-poisson-brackets-and-observables)
   - [7.1 Evolution of a General Function](#71-evolution-of-a-general-function)
   - [7.2 Fundamental Brackets and Algebraic Rules](#72-fundamental-brackets-and-algebraic-rules)
   - [7.3 Conservation Laws Beyond Cyclic Coordinates](#73-conservation-laws-beyond-cyclic-coordinates)
   - [7.4 Connection with Quantum Mechanics](#74-connection-with-quantum-mechanics)
8. [Reading Motion from Phase Space](#8-reading-motion-from-phase-space)
   - [8.1 The Hamiltonian Vector Field](#81-the-hamiltonian-vector-field)
   - [8.2 Uniqueness and the Meaning of Noncrossing](#82-uniqueness-and-the-meaning-of-noncrossing)
   - [8.3 Equilibria, Stability, and Separatrices](#83-equilibria-stability-and-separatrices)
9. [Canonical Transformations](#9-canonical-transformations)
   - [9.1 Preserving the Coordinate–Momentum Structure](#91-preserving-the-coordinatemomentum-structure)
   - [9.2 Generating Functions](#92-generating-functions)
10. [Symmetry Generators and Noether's Theorem](#10-symmetry-generators-and-noethers-theorem)
11. [Liouville's Theorem](#11-liouvilles-theorem)
   - [11.1 Incompressibility of Hamiltonian Flow](#111-incompressibility-of-hamiltonian-flow)
   - [11.2 Density Along a Trajectory](#112-density-along-a-trajectory)
   - [11.3 Stability Does Not Mean Attraction](#113-stability-does-not-mean-attraction)
12. [Two Phase Portraits](#12-two-phase-portraits)
   - [12.1 The Simple Harmonic Oscillator](#121-the-simple-harmonic-oscillator)
   - [12.2 A Bead on a Fixed Parabolic Wire](#122-a-bead-on-a-fixed-parabolic-wire)
   - [12.3 Numerical Integration and Its Limits](#123-numerical-integration-and-its-limits)
13. [Integrability, Action–Angle Variables, and Chaos](#13-integrability-actionangle-variables-and-chaos)
   - [13.1 Action–Angle Variables for an Oscillator](#131-actionangle-variables-for-an-oscillator)
   - [13.2 Integrable Motion and Invariant Tori](#132-integrable-motion-and-invariant-tori)
   - [13.3 Hamiltonian Chaos and Poincaré Sections](#133-hamiltonian-chaos-and-poincaré-sections)
14. [A Practical Workflow and Concept Checks](#14-a-practical-workflow-and-concept-checks)

---

## 1. From Configuration Space to Phase Space

### 1.1 A Configuration Is Not a Complete State

A point in **configuration space (位形空间)** specifies the generalized coordinates $q_1,\ldots,q_N$. It tells us where the system is, but generally does not tell us how it will move. A pendulum at its lowest point, for instance, may be at rest or passing through with either sign of angular velocity.

For a regular Lagrangian system, a complete initial state at a specified time $t_0$ can be given by

$$
\bigl(\boldsymbol q(t_0),\dot{\boldsymbol q}(t_0)\bigr).
$$

Hamiltonian mechanics describes the same state using the coordinates and their conjugate momenta:

$$
\boxed{\bigl(\boldsymbol q(t_0),\boldsymbol p(t_0)\bigr).}
$$

The space of these coordinate–momentum pairs is **phase space (相空间)**. For $N$ independent generalized coordinates, its dimension is $2N$.

> **Degrees of freedom and state variables.** The system still has $N$ degrees of freedom. Its $N$ second-order Lagrange equations require $2N$ initial data; its $2N$ first-order Hamilton equations require the same number. Changing formulation does not double the physical freedom or introduce new physics.

We assume that constraints have been incorporated into independent coordinates and that the remaining Lagrangian is regular. We also assume sufficient smoothness for local uniqueness of the equations of motion. Singular Lagrangians require an additional treatment of constraints in phase space.

![Different microscopic states represented by points in phase space.](HamiltonianMechanicsImage/generated/phase-space-states.png)
**Figure 1:** Each point represents a complete state, including positions and momenta. The box is schematic; the true space generally has more than three dimensions. The volume-preserving deformation anticipates Liouville's theorem in Section 11.

------

### 1.2 Canonical Momentum and Mechanical Momentum

The momentum **conjugate (共轭)** to $q_i$ is defined by

$$
\boxed{p_i=\frac{\partial L}{\partial\dot q_i}.}
$$

It is also called the **canonical momentum (正则动量)**. It need not be a component of the ordinary mechanical momentum $m\boldsymbol v$.

For a Cartesian coordinate with $L=\tfrac12m\dot x^2-U(x)$, we have $p_x=m\dot x$. For an angular coordinate with kinetic energy $\tfrac12mr^2\dot\varphi^2$, we have $p_\varphi=mr^2\dot\varphi$, which has the units of angular momentum. More generally, the units of $p_iq_i$ are those of action, or energy multiplied by time.

For a velocity-dependent interaction, even a Cartesian canonical momentum can differ from $m\boldsymbol v$. We must calculate $p_i$ from its definition before constructing the Hamiltonian.

The phrase “$q$ and $p$ are independent” means that they are independent coordinates on phase space. We hold $p$ fixed when taking $\partial H/\partial q$, and hold $q$ fixed when taking $\partial H/\partial p$. It does not mean that their values along a physical trajectory are unrelated: Hamilton's equations determine their coupled evolution.

------

## 2. The Legendre Transform

### 2.1 Replacing Velocities by Momenta

Start with $L(\boldsymbol q,\dot{\boldsymbol q},t)$ and define all momenta. To replace velocities by momenta, we must solve

$$
p_i=\frac{\partial L}{\partial\dot q_i}
\quad\text{for}\quad
\dot q_i=v_i(\boldsymbol q,\boldsymbol p,t).
$$

The local invertibility condition is

$$
\boxed{
\det W\ne0,
\qquad
W_{ij}=\frac{\partial^2L}{\partial\dot q_i\partial\dot q_j}.
}
$$

The matrix $W$ is the velocity Hessian. Nonsingularity ensures a locally unique inverse; it does not by itself guarantee a single inverse valid throughout the entire phase space. Positive definiteness is a common sufficient condition in ordinary mechanical systems, but is stronger than the local condition we need.

The **Hamiltonian (哈密顿量)** is the Legendre transform of $L$ with respect to the velocities:

$$
\boxed{
H(\boldsymbol q,\boldsymbol p,t)
=\sum_{i=1}^{N}p_i v_i(\boldsymbol q,\boldsymbol p,t)
-L\bigl(\boldsymbol q,\boldsymbol v(\boldsymbol q,\boldsymbol p,t),t\bigr).
}
$$

Coordinates and time are held fixed during this transform. All velocities must be eliminated before differentiating $H$ in canonical variables.

For one degree of freedom with

$$
L=\frac12a(q)\dot q^2-U(q),\qquad a(q)>0,
$$

we obtain

$$
p=a(q)\dot q,\qquad
v(q,p)=\frac{p}{a(q)},\qquad
\boxed{H(q,p)=\frac{p^2}{2a(q)}+U(q).}
$$

The coefficient $a(q)$ may depend on position. This matters when taking $\partial H/\partial q$.

------

### 2.2 Why Substitution Alone Is Not the Legendre Transform

Simply substituting $v(q,p)$ into $L$ gives the composite function

$$
\widetilde L(q,p)=L(q,v(q,p)).
$$

This substitution is legitimate, but $\widetilde L$ is not the Hamiltonian. In particular, its derivatives include extra chain-rule terms:

$$
\left.\frac{\partial\widetilde L}{\partial q}\right|_p
=
\left.\frac{\partial L}{\partial q}\right|_{\dot q}
+\frac{\partial L}{\partial\dot q}
\left.\frac{\partial v}{\partial q}\right|_p.
$$

The additional term $pv$ in $H=pv-\widetilde L$ cancels precisely the unwanted derivative of $v$. This is what makes Hamilton's equations take their simple form.

The geometry explains the same idea. Fix all other variables and consider a function $f(v)$. At a point where $p=f'(v)$, its tangent line, written using a running horizontal coordinate $u$, is

$$
y=f(v)+p(u-v)=pu-g(p),
\qquad g(p)=pv-f(v).
$$

Thus $g(p)$ is the negative intercept of the tangent having slope $p$. Where the slope–point correspondence is invertible, we can reconstruct the original function from this family of tangents. The derivative and inverse transform are

$$
\frac{dg}{dp}=v,
\qquad
f(v)=pv-g(p),\quad p=p(v).
$$

> **A small algebraic illustration.** For $f(v)=(v-b)^2/2$, the slope is $p=v-b$. Substitution alone gives $f(v(p))=p^2/2$, which does not retain $b$ if the inverse relation is discarded. The Legendre transform gives $g(p)=p^2/2+bp$, and $g'(p)=p+b=v$. An ordinary change of variables loses no information if its inverse map is kept; the Legendre transform encodes the needed relation in the transformed function itself.

------

## 3. Hamilton's Equations

### 3.1 Derivation for One Degree of Freedom

We first suppress explicit time dependence to make the chain rule easy to see. Write

$$
H(q,p)=pv(q,p)-L(q,v(q,p)).
$$

At fixed $p$,

$$
\begin{aligned}
\frac{\partial H}{\partial q}
&=p\frac{\partial v}{\partial q}
-\frac{\partial L}{\partial q}
-\frac{\partial L}{\partial\dot q}\frac{\partial v}{\partial q}\\
&=-\frac{\partial L}{\partial q},
\end{aligned}
$$

because $\partial L/\partial\dot q=p$. Along a physical trajectory, the Euler–Lagrange equation gives $\partial L/\partial q=\dot p$, so

$$
\dot p=-\frac{\partial H}{\partial q}.
$$

At fixed $q$,

$$
\begin{aligned}
\frac{\partial H}{\partial p}
&=v+p\frac{\partial v}{\partial p}
-\frac{\partial L}{\partial\dot q}\frac{\partial v}{\partial p}\\
&=v.
\end{aligned}
$$

On the trajectory, $v=\dot q$. Hence the two **Hamilton equations (哈密顿正则方程)** are

$$
\boxed{
\dot q=\frac{\partial H}{\partial p},
\qquad
\dot p=-\frac{\partial H}{\partial q}.
}
$$

For $H=p^2/(2m)+U(q)$, these reduce to

$$
\dot q=\frac{p}{m},\qquad \dot p=-U'(q).
$$

They give the velocity and Newton's force law. For a general canonical coordinate, however, $p$ need not equal $m\dot q$ and $-\partial H/\partial q$ need not be a Cartesian force.

------

### 3.2 Several Coordinates and Explicit Time Dependence

The differential of the Legendre transform is

$$
\begin{aligned}
dH
&=\sum_i\left(v_i\,dp_i+p_i\,dv_i\right)
-\sum_i\left(\frac{\partial L}{\partial q_i}dq_i
+\frac{\partial L}{\partial\dot q_i}dv_i\right)
-\frac{\partial L}{\partial t}dt\\
&=\sum_i\left(v_i\,dp_i-\frac{\partial L}{\partial q_i}dq_i\right)
-\frac{\partial L}{\partial t}dt.
\end{aligned}
$$

The $dv_i$ terms cancel by the definition of momentum. Compare this expression with

$$
dH=\sum_i\left(\frac{\partial H}{\partial q_i}dq_i
+\frac{\partial H}{\partial p_i}dp_i\right)
+\frac{\partial H}{\partial t}dt.
$$

The coefficients yield the Legendre-transform identities

$$
\frac{\partial H}{\partial p_i}=v_i,
\qquad
\left.\frac{\partial H}{\partial q_i}\right|_{\boldsymbol p,t}
=-\left.\frac{\partial L}{\partial q_i}\right|_{\dot{\boldsymbol q},t},
\qquad
\boxed{
\left.\frac{\partial H}{\partial t}\right|_{\boldsymbol q,\boldsymbol p}
=-\left.\frac{\partial L}{\partial t}\right|_{\boldsymbol q,\dot{\boldsymbol q}}.
}
$$

On the right, the derivatives of $L$ are evaluated at $\dot{\boldsymbol q}=\boldsymbol v(\boldsymbol q,\boldsymbol p,t)$. Combining these identities with the Euler–Lagrange equations gives

$$
\boxed{
\dot q_i=\frac{\partial H}{\partial p_i},
\qquad
\dot p_i=-\frac{\partial H}{\partial q_i},
\qquad i=1,\ldots,N.
}
$$

Explicit time dependence does not change the form of these equations. It does affect whether $H$ is conserved, as we will see in Section 5.

------

### 3.3 What the Hamiltonian Formulation Adds

Any regular second-order differential equation can be rewritten as two first-order equations by introducing velocity as a new variable. The distinctive feature of Hamiltonian mechanics is that all $2N$ equations arise from the derivatives of **one function**, with a particular coordinate–momentum pairing and sign structure.

This structure makes cyclic coordinates easy to eliminate, identifies conserved quantities through Poisson brackets, allows canonical changes of variables, and implies conservation of phase-space volume. It does not guarantee that solving a particular problem is easier than using Lagrange's equations.

------

## 4. Stationary Action in Phase Space

### 4.1 Independent Variations and Endpoint Conditions

The **phase-space action (相空间作用量)** is

$$
S[\boldsymbol q,\boldsymbol p]
=\int_{t_i}^{t_f}
\left[\sum_i p_i\dot q_i-H(\boldsymbol q,\boldsymbol p,t)\right]dt.
$$

During the variation, $q_i(t)$ and $p_i(t)$ are independent trial functions. We hold the endpoint times and coordinate values fixed:

$$
\delta q_i(t_i)=\delta q_i(t_f)=0.
$$

No endpoint condition on $\delta p_i$ is needed. In the interior, neither variation is restricted by Hamilton's equations; those equations must emerge from the stationarity condition.

![A phase-space path and a nearby varied path, with time shown as the third coordinate.](HamiltonianMechanicsImage/generated/action-variation.png)
**Figure 2:** Independent variations of coordinates and momenta. The illustration happens to use variations that vanish at both endpoints in momentum as well as position; fixing momentum endpoints is unnecessary for the derivation.

> **Why this does not contradict $p=\partial L/\partial\dot q$.** That relation was used to construct $H$. We then vary an enlarged set of phase-space trial paths. Variation with respect to $p$ enforces $\dot q=\partial H/\partial p$, which restores the momentum–velocity relation on a stationary path. Imposing that relation on every trial path would remove the independent momentum variation.

------

### 4.2 Derivation by Integration by Parts

To first order,

$$
\delta S=\int_{t_i}^{t_f}\sum_i
\left[
\dot q_i\,\delta p_i+p_i\,\delta\dot q_i
-\frac{\partial H}{\partial q_i}\delta q_i
-\frac{\partial H}{\partial p_i}\delta p_i
\right]dt.
$$

Integrate the $p_i\delta\dot q_i$ term by parts:

$$
\int_{t_i}^{t_f}p_i\delta\dot q_i\,dt
=\left[p_i\delta q_i\right]_{t_i}^{t_f}
-\int_{t_i}^{t_f}\dot p_i\delta q_i\,dt.
$$

The boundary term vanishes because the coordinates are fixed at the endpoints. We obtain

$$
\delta S=\int_{t_i}^{t_f}\sum_i
\left[
\left(\dot q_i-\frac{\partial H}{\partial p_i}\right)\delta p_i
-\left(\dot p_i+\frac{\partial H}{\partial q_i}\right)\delta q_i
\right]dt.
$$

Since the interior variations are arbitrary and independent, $\delta S=0$ gives Hamilton's equations.

**Stationary action (驻定作用量)** means that the first variation vanishes. It need not be a minimum. The phase-space and configuration-space principles have the same dynamical content when the Legendre transform is regular.

![Two routes to Hamilton's equations, through configuration-space or phase-space variation.](HamiltonianMechanicsImage/generated/variational-routes.png)
**Figure 3:** We may vary the configuration-space action and then change variables, or first form the phase-space action and then vary it.

A total derivative $dF(\boldsymbol q,t)/dt$ changes the configuration-space action by $F(t_f)-F(t_i)$. Its variation vanishes when the coordinate endpoints and endpoint times are fixed, even if this boundary difference is not zero. Thus equivalent Lagrangians need not give numerically identical actions. The analogous boundary-term freedom will underlie canonical transformations in Section 9.

------

## 5. The Hamiltonian, Energy, and Time Dependence

### 5.1 When Is the Hamiltonian Conserved?

An explicit time dependence is a dependence on the argument $t$ while the other arguments are held fixed. An implicit time dependence arises because $q_i(t)$ and $p_i(t)$ move along a trajectory. A Hamiltonian can vary implicitly through both sets of variables while their contributions cancel.

Indeed, along a solution,

$$
\begin{aligned}
\frac{dH}{dt}
&=\sum_i\left(\frac{\partial H}{\partial q_i}\dot q_i
+\frac{\partial H}{\partial p_i}\dot p_i\right)
+\frac{\partial H}{\partial t}\\
&=\sum_i\left(\frac{\partial H}{\partial q_i}\frac{\partial H}{\partial p_i}
-\frac{\partial H}{\partial p_i}\frac{\partial H}{\partial q_i}\right)
+\frac{\partial H}{\partial t}.
\end{aligned}
$$

Therefore

$$
\boxed{\frac{dH}{dt}=\frac{\partial H}{\partial t}=-\frac{\partial L}{\partial t}.}
$$

The total-derivative equality applies along solutions. The relation between the two partial derivatives is an identity of the Legendre transform, with the respective fixed variables specified in Section 3.2.

An **autonomous Hamiltonian (自治哈密顿量)** has no explicit time dependence. It is conserved along every solution:

$$
\frac{\partial H}{\partial t}=0
\quad\Longrightarrow\quad H=\text{constant}.
$$

This conclusion does not require identifying $H$ with the mechanical energy.

------

### 5.2 When Does the Hamiltonian Equal Mechanical Energy?

We state the relevant conclusions here; moving-constraint examples and their derivations are treated in the earlier lectures.

For the standard nonrelativistic Lagrangian $L=T-U$, with $U$ independent of generalized velocities, a common sufficient condition for $H=E=T+U$ is that the map from generalized coordinates to inertial Cartesian positions has no explicit time dependence. Then $T$ is homogeneous of degree two in the generalized velocities and $\sum_i p_i\dot q_i=2T$.

If the positions are instead $\boldsymbol r_a(\boldsymbol q,t)$, the exact relation for this class of Lagrangians is

$$
\boxed{
H=E-\sum_a\boldsymbol P_a\cdot
\left.\frac{\partial\boldsymbol r_a}{\partial t}\right|_{\boldsymbol q},
\qquad
\boldsymbol P_a=m_a\dot{\boldsymbol r}_a,
\qquad E=T+U.
}
$$

Here $a$ labels particles and $\boldsymbol P_a$ is mechanical momentum in the chosen inertial frame. Thus **$H\ne E$ precisely when the summed correction is nonzero**. A moving constraint or time-dependent coordinate map can produce this correction, but its mere presence does not force the correction to be nonzero at every state.

For velocity-dependent interactions, the sufficient conditions above no longer apply directly: calculate $H=\sum_i p_i\dot q_i-L$ and identify the physical energy separately. Velocity dependence alone does not imply $H\ne E$. We also keep the chosen Lagrangian and energy reference fixed; adding an explicitly time-dependent total derivative to $L$ can shift the canonical Hamiltonian without changing the motion.

| Question | What determines the answer? |
| --- | --- |
| Is $H$ the mechanical energy $E$? | The Lagrangian, coordinate choice, and the energy identification described above. |
| Is $H$ conserved? | Its explicit time derivative: $dH/dt=\partial H/\partial t$. |

Neither property implies the other. In particular, an explicitly time-dependent potential need not prevent $H=E$, while an autonomous reduced Hamiltonian need not equal inertial-frame mechanical energy.

------

## 6. Cyclic Coordinates and Reduction

A coordinate $q_s$ is **cyclic or ignorable (循环坐标)** if the Hamiltonian does not depend on it:

$$
\frac{\partial H}{\partial q_s}=0
\quad\Longrightarrow\quad
\boxed{p_s=c,}
$$

where $c$ is fixed by the initial state. In the same coordinate system, the Legendre-transform identity $H_{q_s}=-L_{q_s}$ shows that a coordinate is cyclic in $H$ if and only if it is cyclic in $L$.

Suppose, for clarity, that the system has two degrees of freedom and

$$
H=H(q_1,p_1,p_2,t),\qquad p_2=c.
$$

The remaining canonical pair obeys Hamilton's equations for

$$
H_{\mathrm{red}}(q_1,p_1,t;c)=H(q_1,p_1,c,t).
$$

This reduces the problem to one degree of freedom. If the omitted coordinate is needed, reconstruct it afterward from

$$
\boxed{
\dot q_2=
\left.\frac{\partial H}{\partial p_2}\right|_{p_2=c}.
}
$$

Take this derivative before discarding the dependence on $p_2$. A constant $p_2$ does not generally mean a constant $\dot q_2$.

> **Reduction requires care in the Lagrangian formulation.** Solving a conserved-momentum relation for $\dot q_2$ and inserting it directly into $L$ does not generally give the correct reduced variational problem. A partial Legendre transform, the Routh procedure, is needed. The direct substitution $p_2=c$ into $H$ is valid here because $q_2$ is absent and the remaining variables retain their canonical pairing.

A conserved quantity need not appear as a cyclic momentum in the current coordinates. The broader conservation test in the next section detects such quantities as well.

------

## 7. Poisson Brackets and Observables

### 7.1 Evolution of a General Function

An **observable (可观测量)** in classical mechanics is a function $F(\boldsymbol q,\boldsymbol p,t)$ on phase space, possibly with explicit time dependence. Position, momentum, angular momentum, and energy are examples.

The chain rule and Hamilton's equations give

$$
\frac{dF}{dt}
=\frac{\partial F}{\partial t}
+\sum_i\left(
\frac{\partial F}{\partial q_i}\frac{\partial H}{\partial p_i}
-\frac{\partial F}{\partial p_i}\frac{\partial H}{\partial q_i}
\right).
$$

We define the **Poisson bracket (泊松括号)** by

$$
\boxed{
\{A,B\}=\sum_i\left(
\frac{\partial A}{\partial q_i}\frac{\partial B}{\partial p_i}
-\frac{\partial A}{\partial p_i}\frac{\partial B}{\partial q_i}
\right).
}
$$

All derivatives in the bracket are taken at the same fixed time. Our sign convention is $\{q_i,p_j\}=\delta_{ij}$. With this convention,

$$
\boxed{\frac{dF}{dt}=\frac{\partial F}{\partial t}+\{F,H\}.}
$$

For a function with no explicit time dependence, $\{F,H\}$ gives its rate of change. This is the precise sense in which **the Hamiltonian generates time evolution**. It remains true even when $H$ is not the mechanical energy or is itself explicitly time dependent.

For a short interval,

$$
F(t+\Delta t)-F(t)
=\left(\frac{\partial F}{\partial t}+\{F,H\}\right)_t\Delta t
+O((\Delta t)^2).
$$

The bracket gives an instantaneous rate, not in general an exact finite-time increment.

------

### 7.2 Fundamental Brackets and Algebraic Rules

The fundamental brackets are

$$
\boxed{
\{q_i,q_j\}=0,\qquad
\{p_i,p_j\}=0,\qquad
\{q_i,p_j\}=\delta_{ij}.
}
$$

In particular $\{p_i,q_j\}=-\delta_{ij}$. More generally,

$$
\{q_i,F\}=\frac{\partial F}{\partial p_i},
\qquad
\{p_i,F\}=-\frac{\partial F}{\partial q_i}.
$$

Hamilton's equations are therefore $\dot q_i=\{q_i,H\}$ and $\dot p_i=\{p_i,H\}$.

The bracket satisfies four useful rules, for constants $a,b$:

$$
\begin{aligned}
\{A,B\}&=-\{B,A\} &&\text{(antisymmetry)},\\
\{aA+bB,C\}&=a\{A,C\}+b\{B,C\} &&\text{(linearity)},\\
\{AB,C\}&=A\{B,C\}+B\{A,C\} &&\text{(product rule)},\\
\{A,\{B,C\}\}+\{B,\{C,A\}\}+\{C,\{A,B\}\}&=0
&&\text{(Jacobi identity)}.
\end{aligned}
$$

The product rule is often called the **Leibniz rule (莱布尼茨法则)**; it is not an associativity rule. In general, nested Poisson brackets are not associative.

For instance, using the fundamental brackets and the product rule,

$$
\left\{q,\frac{p^2}{2m}\right\}=\frac{p}{m},
\qquad
\{p,U(q)\}=-U'(q),
$$

which immediately recovers the equations for $H=p^2/(2m)+U(q)$.

------

### 7.3 Conservation Laws Beyond Cyclic Coordinates

A **constant of motion (运动常量)** is a phase-space function whose value stays constant along every trajectory in the region under consideration. Its condition is

$$
\boxed{\frac{\partial F}{\partial t}+\{F,H\}=0.}
$$

If $F$ has no explicit time dependence, this reduces to $\{F,H\}=0$: we say that $F$ **Poisson commutes** with $H$. If $F$ is explicitly time dependent, a vanishing bracket alone is not sufficient.

As a simple check, for a free particle $H=p^2/(2m)$,

$$
F=q-\frac{pt}{m},\qquad
\frac{\partial F}{\partial t}=-\frac{p}{m},\qquad
\{F,H\}=\frac{p}{m}.
$$

Thus $F$ is conserved despite its explicit time dependence. It records the position extrapolated back to $t=0$.

The Jacobi identity also implies that if $A$ and $B$ are constants of motion, their bracket $\{A,B\}$ is a constant of motion. The result remains true with explicit time dependence when the full conservation condition is used. However, the new bracket can vanish or depend on the already-known constants; it need not provide a new independent first integral.

Taking $F=H$ gives $\{H,H\}=0$ automatically and recovers $dH/dt=\partial H/\partial t$. Antisymmetry does not make an explicitly time-dependent Hamiltonian conserved.

------

### 7.4 Connection with Quantum Mechanics

The corresponding **Heisenberg equation (海森堡运动方程)** is

$$
\boxed{
\frac{d\widehat F}{dt}
=\frac{\partial\widehat F}{\partial t}
+\frac{1}{i\hbar}[\widehat F,\widehat H],
\qquad
[\widehat F,\widehat H]=\widehat F\widehat H-\widehat H\widehat F.
}
$$

The sign agrees with our classical convention through the formal correspondence

$$
\{F,H\}\quad\longleftrightarrow\quad
\frac{1}{i\hbar}[\widehat F,\widehat H].
$$

In particular, the canonical relations correspond to $[\widehat q_i,\widehat p_j]=i\hbar\delta_{ij}$. This structural connection helps explain the importance of Hamiltonian mechanics, but it is not a universal rule that maps every classical function to a uniquely ordered quantum operator.

------

## 8. Reading Motion from Phase Space

### 8.1 The Hamiltonian Vector Field

Choose the grouped ordering

$$
z=(q_1,\ldots,q_N,p_1,\ldots,p_N)^{\mathsf T},
\qquad
J=\begin{pmatrix}0&I\\-I&0\end{pmatrix}.
$$

Hamilton's equations become

$$
\boxed{\dot z=J\nabla_z H,\qquad J^{\mathsf T}=-J.}
$$

This is a vector field: at each state and time, it specifies the direction and rate of motion. The matrix $J$ exchanges the coordinate and momentum derivatives with the required minus sign. After choosing suitable units, the one-pair picture resembles rotating the gradient through a right angle; it is not gradient descent.

For autonomous $H$,

$$
\frac{dH}{dt}=(\nabla H)^{\mathsf T}J\nabla H=0.
$$

Thus the vector field is tangent to constant-$H$ surfaces. A noncritical energy surface has dimension $2N-1$. Only for one degree of freedom is this surface a curve; for $N>1$, specifying the energy alone generally leaves many possible trajectories.

![Smooth phase-space trajectories through distinct initial states.](HamiltonianMechanicsImage/generated/phase-space-flow.png)
**Figure 4:** A schematic Hamiltonian flow. The arrows from the “initial conditions” label identify different initial states; they are not trajectories emerging from one common state.

------

### 8.2 Uniqueness and the Meaning of Noncrossing

For a smooth autonomous Hamiltonian, distinct trajectories cannot intersect in the full phase space: at an intersection the same initial state would have two different futures, contradicting uniqueness. Returning to exactly the same state implies periodic continuation, rather than a transverse self-crossing.

Two qualifications matter:

- A projection onto configuration space, or onto only some of the phase-space coordinates, can cross. The omitted coordinates distinguish the states.
- For explicitly time-dependent $H$, the same $(q,p)$ reached at different times need not have the same velocity. Noncrossing then applies at the same time, or to trajectories in the extended space $(z,t)$, not indiscriminately to their projections onto $z$ alone.

Uniqueness is compatible with sensitive dependence on initial conditions. Nearby initial states may separate rapidly while each exact state still has a unique evolution.

------

### 8.3 Equilibria, Stability, and Separatrices

For an autonomous Hamiltonian, an **equilibrium (平衡点)** satisfies

$$
\nabla H(z_*)=0.
$$

For one degree of freedom with $H=p^2/(2m)+U(q)$, this requires $p_*=0$ and $U'(q_*)=0$. Linearizing about the equilibrium gives

$$
\delta\dot q=\frac{\delta p}{m},\qquad
\delta\dot p=-U''(q_*)\delta q,
\qquad
\lambda^2=-\frac{U''(q_*)}{m}.
$$

If $U''(q_*)>0$, the equilibrium is a center with small oscillations. Nearby trajectories remain nearby, but do not approach the center as time passes. If $U''(q_*)<0$, the equilibrium is a saddle: perturbations grow in one direction and decay in another. If $U''(q_*)=0$, this linear test is inconclusive and higher-order terms must be examined.

A **separatrix (分界轨道)** separates qualitatively different types of motion, such as oscillation and rotation. It commonly passes through a saddle in the geometric phase portrait. A nonstationary trajectory approaches a smooth saddle only asymptotically; it does not arrive at the equilibrium in finite time and then leave by a different branch.

A compact regular one-dimensional energy component is a periodic orbit. An energy contour containing an equilibrium need not have a finite period. In more than one degree of freedom, bounded motion need not be periodic at all.

------

## 9. Canonical Transformations

### 9.1 Preserving the Coordinate–Momentum Structure

A **canonical transformation (正则变换)** is a smooth, locally invertible change

$$
Q_i=Q_i(\boldsymbol q,\boldsymbol p,t),
\qquad P_i=P_i(\boldsymbol q,\boldsymbol p,t)
$$

that preserves the canonical structure. With a suitable transformed Hamiltonian $K$, the new variables obey

$$
\dot Q_i=\frac{\partial K}{\partial P_i},
\qquad \dot P_i=-\frac{\partial K}{\partial Q_i}.
$$

The new coordinates can mix old positions and momenta. They need not be literal positions in physical space. At each fixed time, a practical test is

$$
\boxed{
\{Q_i,Q_j\}_{q,p}=0,\qquad
\{P_i,P_j\}_{q,p}=0,\qquad
\{Q_i,P_j\}_{q,p}=\delta_{ij}.
}
$$

The subscripts mean that the brackets are evaluated using the original canonical variables. Equivalently, Poisson brackets of arbitrary observables have the same value in either set of canonical variables.

For example, with a constant nonzero scale factor $c$,

$$
Q=cq,\qquad P=\frac{p}{c}
$$

is canonical because $\{Q,P\}=1$. Stretching a coordinate requires a compensating rescaling of its conjugate momentum.

For a time-independent canonical transformation, $K$ is the original $H$ re-expressed in the new variables. For a time-dependent transformation, $K$ generally has an additional term: substitution alone is insufficient.

> **Volume preservation is necessary, but in general not sufficient.** A canonical transformation preserves the symplectic form $\sum_i dq_i\wedge dp_i$, and hence the full phase-space volume. For one canonical pair, preserving oriented area is equivalent to the local canonical condition. For several pairs, determinant one alone is insufficient. For example, $(Q_1,P_1,Q_2,P_2)=(2q_1,p_1,q_2/2,p_2)$ preserves four-dimensional volume but has $\{Q_1,P_1\}=2$ and $\{Q_2,P_2\}=1/2$, so it is not canonical. Individual projected coordinate–momentum areas also need not be preserved when pairs are mixed.

------

### 9.2 Generating Functions

One efficient way to construct a canonical transformation is through a **generating function (生成函数)**. Locally, the old and new action one-forms may differ by an exact differential:

$$
\sum_i p_i\,dq_i-H\,dt
=\sum_i P_i\,dQ_i-K\,dt+dF_1(\boldsymbol q,\boldsymbol Q,t).
$$

Comparing coefficients gives

$$
p_i=\frac{\partial F_1}{\partial q_i},\qquad
P_i=-\frac{\partial F_1}{\partial Q_i},\qquad
K=H+\frac{\partial F_1}{\partial t}.
$$

Another useful choice is $F_2(\boldsymbol q,\boldsymbol P,t)=F_1+\sum_i Q_iP_i$, for which

$$
\boxed{
p_i=\frac{\partial F_2}{\partial q_i},\qquad
Q_i=\frac{\partial F_2}{\partial P_i},\qquad
K=H+\frac{\partial F_2}{\partial t}.
}
$$

We solve the first equations for the new momenta, obtain the new coordinates, and finally express $K$ in $(Q,P,t)$. The relevant mixed Hessian must be nonsingular to carry out this local inversion. A particular type of generating function need not cover every transformation globally.

For the identity transformation, $F_2=\sum_i q_iP_i$ gives $p_i=P_i$, $Q_i=q_i$, and $K=H$.

The exact differential changes the action by a boundary term. Its numerical value need not vanish; what matters for a variational derivation is that the endpoint variations are compatible with that boundary term. The local one-form identity provides the canonical equations independently of a claim that the two action values are equal.

------

## 10. Symmetry Generators and Noether's Theorem

Let $G(\boldsymbol q,\boldsymbol p)$ generate an infinitesimal canonical displacement at fixed time:

$$
\delta q_i=\epsilon\frac{\partial G}{\partial p_i},
\qquad
\delta p_i=-\epsilon\frac{\partial G}{\partial q_i}.
$$

For any observable $F$, this gives

$$
\boxed{\delta F=\epsilon\{F,G\}.}
$$

This convention describes an active displacement of the phase-space point. The parameter $\epsilon$ carries whatever units make $\epsilon G$ have units of action.

For $G=p_s$, we have $\delta q_s=\epsilon$ and all other changes vanish: conjugate momentum generates a translation of its coordinate. In Cartesian coordinates, $G=\ell_z=xp_y-yp_x$ generates an infinitesimal rotation about the $z$ axis:

$$
\delta x=-\epsilon y,\qquad \delta y=\epsilon x,
\qquad
\delta p_x=-\epsilon p_y,\qquad \delta p_y=\epsilon p_x.
$$

If a time-independent generator leaves $H$ unchanged, then

$$
\delta H=\epsilon\{H,G\}=0.
$$

By antisymmetry, $\{G,H\}=0$, and therefore $dG/dt=0$. This is **Noether's theorem (诺特定理)** in Hamiltonian language: the generator of a continuous canonical symmetry is a conserved quantity. It includes conservation of canonical momentum for translation symmetry and angular momentum for rotation symmetry.

For time evolution, choose $G=H$ and $\epsilon=dt$. Then $\delta q_i=\dot q_i\,dt$ and $\delta p_i=\dot p_i\,dt$. When an observable has its own explicit time dependence, its full change also contains $\partial F/\partial t\,dt$.

> **Time-dependent generators.** If $G$ depends explicitly on time, the conservation condition is $\partial G/\partial t+\{G,H\}=0$. The simpler statement “$\{G,H\}=0$ implies conservation” applies only when $\partial G/\partial t=0$.

------

## 11. Liouville's Theorem

### 11.1 Incompressibility of Hamiltonian Flow

Consider an ensemble of systems governed by the same Hamiltonian, with different initial states. Each member is represented by one point in the full phase space. A small cloud of points can stretch, shear, and fold as it evolves.

The divergence of the Hamiltonian vector field is

$$
\begin{aligned}
\nabla_z\cdot\dot z
&=\sum_i\left(\frac{\partial\dot q_i}{\partial q_i}
+\frac{\partial\dot p_i}{\partial p_i}\right)\\
&=\sum_i\left(
\frac{\partial^2H}{\partial q_i\partial p_i}
-\frac{\partial^2H}{\partial p_i\partial q_i}
\right)=0.
\end{aligned}
$$

The last equality assumes continuous second derivatives of $H$. A region $\Omega(t)$ transported by this flow therefore satisfies

$$
\boxed{
\frac{d}{dt}\int_{\Omega(t)}d\Gamma=0,
\qquad d\Gamma=\prod_{i=1}^{N}dq_i\,dp_i.
}
$$

This is **Liouville's theorem (刘维尔定理)**. It concerns a moving region of phase space, not the ordinary volume occupied by particles in physical space. It holds even when $H$ depends explicitly on time or is not equal to mechanical energy.

------

### 11.2 Density Along a Trajectory

Let $\rho(z,t)$ be the ensemble probability density per unit canonical phase volume, with $\int\rho\,d\Gamma=1$. Conservation of probability gives the continuity equation

$$
\frac{\partial\rho}{\partial t}+\nabla_z\cdot(\rho\dot z)=0.
$$

Using the zero divergence of $\dot z$,

$$
\boxed{
\frac{D\rho}{Dt}
=\frac{\partial\rho}{\partial t}+\{\rho,H\}=0.
}
$$

Here $D/Dt$ follows a moving phase-space point. The density attached to that moving point is unchanged. At a fixed location, however, $\partial\rho/\partial t$ can be nonzero because different parts of the cloud pass through it.

A stationary density satisfies $\partial\rho/\partial t=0$, hence $\{\rho,H\}=0$. For an autonomous Hamiltonian, $\rho=f(H)$ is one possible stationary distribution when it can be normalized; Liouville's theorem does not require every distribution to have this form.

> **Canonical volume matters.** The unweighted measure $\prod_i dq_i\,d\dot q_i$ need not be preserved. Under the regular momentum–velocity map, $d\Gamma=|\det W|\prod_i dq_i\,d\dot q_i$. The corresponding weighted measure represents canonical volume in velocity variables.

------

### 11.3 Stability Does Not Mean Attraction

Volume preservation prevents a positive-volume set of initial states from collapsing onto a lower-dimensional attracting point or limit cycle in the full smooth Hamiltonian phase space. A stable oscillator center is therefore not an attractor: nearby states continue to move on nearby orbits.

Hamiltonian chaos is also compatible with Liouville's theorem. A cloud may stretch rapidly in some directions while contracting in others and preserving its total volume. Rapid separation does not imply a loss of uniqueness or a failure of invertibility of the exact flow. It does make prediction and reconstruction difficult when initial data and numerical calculations have finite precision.

These statements concern the full canonical system. A dissipative reduced description or a projection onto selected variables can display contraction and apparent attraction.

------

## 12. Two Phase Portraits

### 12.1 The Simple Harmonic Oscillator

For a **simple harmonic oscillator (简谐振子)**,

$$
H(q,p)=\frac{p^2}{2m}+\frac12kq^2,
\qquad \omega=\sqrt{\frac{k}{m}},
\qquad m,k>0.
$$

Hamilton's equations are

$$
\dot q=\frac{p}{m},\qquad \dot p=-kq.
$$

Here $H$ equals the mechanical energy and is conserved. For $H=E>0$,

$$
\boxed{\frac{p^2}{2mE}+\frac{q^2}{2E/k}=1.}
$$

The trajectories are ellipses with semiaxes

$$
q_{\max}=\sqrt{\frac{2E}{k}},
\qquad p_{\max}=\sqrt{2mE}.
$$

![Clockwise elliptical trajectories of a harmonic oscillator.](HamiltonianMechanicsImage/generated/harmonic-oscillator-phase.png)
**Figure 5:** Constant-energy ellipses. With $q$ horizontal and $p$ vertical, the flow is clockwise: at the right turning point, $\dot q=0$ and $\dot p<0$. The negative momentum intercept is $-\sqrt{2mE}$.

The origin is the zero-energy equilibrium. Nearby trajectories remain nearby but never spiral into it. Every nonzero-energy orbit has period $2\pi/\omega$; the period is independent of amplitude for this quadratic Hamiltonian.

------

### 12.2 A Bead on a Fixed Parabolic Wire

A bead of mass $m$ slides without friction on the stationary wire

$$
y=\frac{x^2}{2a},\qquad a>0,
$$

in a vertical plane. Including the length $a$ makes the units explicit. The existing plot uses lengths in units of $a$, so its displayed equation is $y=x^2/2$.

![A bead on a fixed parabola with gravity pointing downward.](HamiltonianMechanicsImage/generated/fixed-parabolic-wire.png)
**Figure 6:** A stationary constraint provides a simple example of coordinate-dependent kinetic energy. The horizontal coordinate $x$ is sufficient to describe the motion.

Since $\dot y=(x/a)\dot x$,

$$
L=\frac12m\left(1+\frac{x^2}{a^2}\right)\dot x^2
-\frac{mg}{2a}x^2.
$$

The canonical momentum is

$$
p_x=m\left(1+\frac{x^2}{a^2}\right)\dot x,
\qquad
\dot x=\frac{p_x}{m(1+x^2/a^2)}.
$$

Notice that $p_x$ is not the horizontal mechanical momentum $m\dot x$: changing $x$ changes the bead's vertical position as well. The Hamiltonian and equations are

$$
\boxed{
H(x,p_x)=\frac{p_x^2}{2m(1+x^2/a^2)}+\frac{mg}{2a}x^2,
}
$$

$$
\boxed{
\dot x=\frac{p_x}{m(1+x^2/a^2)},\qquad
\dot p_x=-\frac{mg}{a}x
+\frac{x p_x^2}{ma^2(1+x^2/a^2)^2}.
}
$$

This Hamiltonian is conserved and equals the bead's mechanical energy. Near the origin, the motion is approximately harmonic with frequency $\sqrt{g/a}$.

For a fixed $H=E>0$,

$$
p_x=\pm\sqrt{2m\left(1+\frac{x^2}{a^2}\right)
\left(E-\frac{mg}{2a}x^2\right)},
\qquad
|x|\le\sqrt{\frac{2aE}{mg}}.
$$

![The vector field and a closed, pinched energy contour for a bead on a parabola.](HamiltonianMechanicsImage/generated/parabolic-bead-phase.png)
**Figure 7:** The exact energy contour and an RK4 trajectory for $m=g=a=1$, $E=2$. The origin is a stable equilibrium. The labels $p_{\min}^{(+)}$ and $p_{\max}^{(+)}$ describe local extrema on the positive branch; the momentum also vanishes at the turning points.

For $E>mga/2$, the positive branch has a local minimum at $x=0$ and two local maxima at

$$
x^2=\frac{aE}{mg}-\frac{a^2}{2}.
$$

Thus the contour can have a pinched shape even though the potential has only one minimum. The shape reflects the coordinate dependence of the kinetic energy and the use of canonical momentum. A nonelliptical orbit does not by itself imply instability or chaos.

------

### 12.3 Numerical Integration and Its Limits

The accompanying [Python script](HamiltonianMechanicsImage/make_figures.py) integrates the bead equations using the classical fourth-order **Runge–Kutta method (龙格–库塔法)**. For $z=(x,p_x)$ and $\dot z=f(z)$,

$$
\begin{aligned}
k_1&=f(z_n),\\
k_2&=f(z_n+\tfrac12\Delta t\,k_1),\\
k_3&=f(z_n+\tfrac12\Delta t\,k_2),\\
k_4&=f(z_n+\Delta t\,k_3),\\
z_{n+1}&=z_n+\frac{\Delta t}{6}(k_1+2k_2+2k_3+k_4).
\end{aligned}
$$

It compares the numerical trajectory with the exact energy contour, measures the energy error, and checks convergence after halving the step size. The calculation uses $m=g=a=1$; see the [figure guide](HamiltonianMechanicsImage/README.md) for its parameters.

The continuous Hamiltonian flow is canonical, but a numerical update need not preserve that property. Ordinary RK4 is not generally symplectic. A small energy error over one tested interval does not establish exact energy conservation or reliable behavior for arbitrarily long times. **Symplectic integrators (辛积分算法)** preserve the canonical structure of each numerical step and are often advantageous for long-time Hamiltonian calculations, although they do not generally preserve the exact Hamiltonian value at every step either.

------

## 13. Integrability, Action–Angle Variables, and Chaos

### 13.1 Action–Angle Variables for an Oscillator

The oscillator suggests a useful question: can we choose canonical variables that describe the size of an orbit and the position along it?

For a closed one-degree-of-freedom orbit, define the **action variable (作用量变量)**

$$
\boxed{I=\frac{1}{2\pi}\oint p\,dq,}
$$

with the integral oriented along the motion. It is the enclosed canonical area divided by $2\pi$. We use the normalization in which its conjugate angle $\theta$ has period $2\pi$. Goldstein's Chapter 11 uses the alternative action $J=\oint p\,dq=2\pi I$, with a correspondingly rescaled angle.

For the harmonic oscillator,

$$
I=\frac{E}{\omega},\qquad
q=\sqrt{\frac{2I}{m\omega}}\sin\theta,
\qquad
p=\sqrt{2m\omega I}\cos\theta.
$$

A direct calculation gives $\{q,p\}_{\theta,I}=1$, so this is a canonical change of variables wherever $I>0$ and a local angle branch is chosen. The angle is undefined at the equilibrium $I=0$.

The transformed Hamiltonian is simply

$$
K(I)=\omega I,
\qquad
\boxed{\dot I=0,\qquad \dot\theta=\omega.}
$$

The action labels the orbit; the angle advances uniformly around it. We have converted an oscillating coordinate into an angle with constant speed, without changing the physical motion.

------

### 13.2 Integrable Motion and Invariant Tori

For an autonomous system with $N$ degrees of freedom, **Liouville integrability (刘维尔可积性)** requires $N$ functionally independent integrals of motion in mutual **involution (对合)**:

$$
\{F_i,F_j\}=0,\qquad i,j=1,\ldots,N,
$$

with the Hamiltonian included among them. Independence means that their gradients are independent on the region considered. Counting arbitrary conserved expressions is not enough.

On a compact, connected, regular common level set of these integrals, the action–angle theorem gives an invariant $N$-torus and canonical variables $(\boldsymbol\theta,\boldsymbol I)$ for which

$$
H=K(\boldsymbol I),\qquad
\dot I_i=0,\qquad
\dot\theta_i=\frac{\partial K}{\partial I_i}=\omega_i(\boldsymbol I).
$$

For fixed actions, the frequencies are constant. If all nonzero frequencies are commensurate, the motion closes after a common period. If they have no integer relation, the motion is **quasiperiodic (准周期)** and is dense on that torus without exactly repeating. Partial resonances can confine the motion to a lower-dimensional subtorus.

Bounded, nonclosing motion is therefore not necessarily chaotic. Also, transforming all coordinates into cyclic ones is a special achievement of integrable systems, not something a canonical transformation can always accomplish.

------

### 13.3 Hamiltonian Chaos and Poincaré Sections

In a nonintegrable system, some bounded trajectories can exhibit **deterministic chaos (确定性混沌)**: infinitesimal initial differences grow rapidly, limiting practical predictability even though the equations determine a unique trajectory.

A quantitative diagnostic is a **Lyapunov exponent (李雅普诺夫指数)**, computed from the linearized evolution of an infinitesimal displacement:

$$
\delta\dot z=J\,D^2H(z(t))\,\delta z,
\qquad
\lambda_{\max}
=\limsup_{t\to\infty}\frac{1}{t}
\ln\frac{\|\delta z(t)\|}{\|\delta z(0)\|}
$$

for a generic initial tangent direction. A positive largest exponent is a standard diagnostic of chaos on a bounded invariant region. Finite-time growth near an unstable equilibrium alone is not enough to establish chaotic motion. The tangent vector can keep growing in the linearized calculation, while the separation of two actual trajectories in a bounded region eventually saturates.

For an autonomous system with two degrees of freedom, phase space is four-dimensional and a regular energy surface is three-dimensional. A **Poincaré section (庞加莱截面)** records successive crossings of a transverse two-dimensional surface inside that energy surface, always in the same direction. It converts a continuous trajectory into a sequence of points.

| Motion | Typical pattern on a transverse section |
| --- | --- |
| Periodic orbit | A finite set of repeating points. |
| Quasiperiodic motion on a two-torus | Points lying on one or more smooth closed curves. |
| Chaotic component | An irregular set of points exploring a two-dimensional region, sometimes with islands and long-lived trapping. |

A finite plot is evidence rather than a mathematical proof of chaos. Numerical accuracy and sufficiently long sampling matter.

An autonomous smooth one-degree-of-freedom Hamiltonian has regular motion confined to one-dimensional energy curves and does not exhibit this sustained bounded Hamiltonian chaos. More degrees of freedom, or explicit time-dependent driving, allow richer dynamics.

The **Kolmogorov–Arnold–Moser theorem (KAM 定理)** explains why many quasiperiodic tori survive sufficiently small smooth perturbations of a nondegenerate integrable Hamiltonian, subject to quantitative nonresonance conditions. It does not assert that every irrational-frequency orbit survives or that every perturbation destroys regularity. Regular and chaotic regions can coexist.

Finally, Hamiltonian chaos does not require a strange attractor. The full canonical flow still preserves phase-space volume and remains invertible wherever the smooth solutions exist. Attractors in dissipative models must be distinguished from chaotic regions of a Hamiltonian system.

------

## 14. A Practical Workflow and Concept Checks

To formulate a regular mechanical problem in Hamiltonian form:

1. Choose independent generalized coordinates consistent with the constraints, and construct $L$.
2. Compute $p_i=\partial L/\partial\dot q_i$ and check whether the momentum–velocity relation can be inverted.
3. Form $H=\sum_i p_i\dot q_i-L$ and eliminate all velocities.
4. Differentiate at fixed canonical variables to obtain Hamilton's equations.
5. Identify cyclic coordinates and other integrals; use $\partial F/\partial t+\{F,H\}=0$ to test conservation.
6. Examine the vector field, equilibria, and constant-energy surfaces before attempting an explicit solution. For numerical work, check convergence as well as the relevant conserved quantities.

The following distinctions summarize the conceptual checks we should make:

| Statement | Precise interpretation |
| --- | --- |
| “The state has $2N$ coordinates.” | The system has $N$ degrees of freedom and needs $2N$ initial data. |
| “Position and momentum are independent.” | They are independent phase-space coordinates; Hamilton's equations relate their evolution. |
| “The Hamiltonian is conserved.” | Its explicit time derivative vanishes along the motion; identifying it with $E$ is a separate question. |
| “A trajectory does not cross another.” | For autonomous smooth flow this holds in full phase space; projections can cross. |
| “The equilibrium is stable.” | Nearby solutions stay nearby; they need not approach the equilibrium. |
| “Phase-space density is constant.” | Fine-grained density is constant following a trajectory, not necessarily at a fixed phase-space location. |
| “A transformation preserves volume.” | This alone does not establish canonicality when there is more than one canonical pair. |
| “The motion is bounded and nonperiodic.” | It may be quasiperiodic or chaotic; boundedness alone does not decide. |
