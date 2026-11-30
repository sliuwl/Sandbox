# Hamiltonian Mechanics B

**Source:** [09HamiltonianMechanics-B.pdf](09HamiltonianMechanics-B.pdf), pp. 1–12; p. 13 is blank.

> **Transcription note.** Visually transcribed from the handwritten pages, retaining their language, derivations, and examples. Substantive corrections and added clarifications are marked. Figures are redrawn with [Python](HamiltonianMechanicsImage/make_figures.py). See [Part A](08HamiltonianMechanics-A.md) for the definition of the Hamiltonian.

## Table of Contents

1. [Time Dependence of the Lagrangian](#1-time-dependence-of-the-lagrangian)
2. [Bead on a Rotating Parabolic Wire](#2-bead-on-a-rotating-parabolic-wire)
   - [2.1 Constraints and Lagrangian](#21-constraints-and-lagrangian)
   - [2.2 Equation of Motion](#22-equation-of-motion)
   - [2.3 Hamiltonian and Mechanical Energy](#23-hamiltonian-and-mechanical-energy)
   - [2.4 Effective Potential and Critical Angular Velocity](#24-effective-potential-and-critical-angular-velocity)
3. [When Does the Hamiltonian Equal the Energy?](#3-when-does-the-hamiltonian-equal-the-energy)
   - [3.1 Time-Dependent Coordinates](#31-time-dependent-coordinates)
   - [3.2 Differentiating the Kinetic Energy](#32-differentiating-the-kinetic-energy)
   - [3.3 General Relation Between Hamiltonian and Energy](#33-general-relation-between-hamiltonian-and-energy)
4. [Work Done by the Rotating Wire](#4-work-done-by-the-rotating-wire)
   - [4.1 Direct Evaluation of the Energy Difference](#41-direct-evaluation-of-the-energy-difference)
   - [4.2 Torque and Power](#42-torque-and-power)
5. [The Lesson of Constraints](#5-the-lesson-of-constraints)

---

## 1. Time Dependence of the Lagrangian

*Source: pp. 1–2.*

For $L(q_k,\dot q_k,t)$, we distinguish **explicit time dependence (显含时间)** through the argument $t$ from **implicit time dependence (隐含时间)** through $q_k(t)$ and $\dot q_k(t)$. Repeated coordinate indices are summed, following the **Einstein summation convention (爱因斯坦求和约定)**.

The differential and total time derivative are

$$
dL=\frac{\partial L}{\partial t}dt
+\frac{\partial L}{\partial q_k}dq_k
+\frac{\partial L}{\partial\dot q_k}d\dot q_k,
$$

$$
\frac{dL}{dt}=\frac{\partial L}{\partial t}
+\frac{\partial L}{\partial q_k}\dot q_k
+\frac{\partial L}{\partial\dot q_k}\ddot q_k.
\tag{1}
$$

We also compute

$$
\begin{aligned}
\frac{d}{dt}\left(\dot q_k\frac{\partial L}{\partial\dot q_k}\right)
&=\ddot q_k\frac{\partial L}{\partial\dot q_k}
+\dot q_k\frac{d}{dt}\left(\frac{\partial L}{\partial\dot q_k}\right)\\
&=\ddot q_k\frac{\partial L}{\partial\dot q_k}
+\dot q_k\frac{\partial L}{\partial q_k},
\end{aligned}
\tag{2}
$$

where the Euler–Lagrange equations were used in the last line. Subtracting (2) from (1),

$$
\frac{dL}{dt}
-\frac{d}{dt}\left(\dot q_k\frac{\partial L}{\partial\dot q_k}\right)
=\frac{\partial L}{\partial t}.
$$

Equivalently,

$$
\frac{\partial L}{\partial t}
-\frac{d}{dt}\left(L-\dot q_k\frac{\partial L}{\partial\dot q_k}\right)=0.
$$

Since $p_k=\partial L/\partial\dot q_k$ and $H=p_k\dot q_k-L$, we obtain

$$
\boxed{\frac{dH}{dt}=-\frac{\partial L}{\partial t}.}
$$

If the Lagrangian is not explicitly time dependent, the Hamiltonian is conserved:

$$
\frac{\partial L}{\partial t}=0
\quad\Longrightarrow\quad
\frac{dH}{dt}=0,
\qquad H=\text{constant}.
$$

This is related to the **Beltrami identity (贝尔特拉米恒等式)**: for a variational integrand $f(y,y')$ independent of the independent variable,

$$
y'\frac{\partial f}{\partial y'}-f=C.
$$

> **Transcription correction (p. 2).** The handwritten line $\partial L/\partial t=dH/dt$ is missing a minus sign. The preceding derivation gives $dH/dt=-\partial L/\partial t$. The conclusion about conservation when $\partial L/\partial t=0$ is unaffected.

------

## 2. Bead on a Rotating Parabolic Wire

### 2.1 Constraints and Lagrangian

*Source: pp. 2–3.*

A bead slides without friction on a parabolic wire,

$$
z=\alpha\rho^2,
\qquad \alpha>0.
$$

A motor forces the wire to rotate about the vertical $z$ axis at a constant angular velocity $\omega$.

![A bead on a parabolic wire rotating around the vertical axis, with cylindrical radius rho and gravity indicated.](HamiltonianMechanicsImage/generated/rotating-parabolic-wire.png)
**Figure 1:** The rotating wire and bead, redrawn from p. 2. The wire is frictionless, but its imposed rotation can transfer energy to the bead.

Using cylindrical coordinates, the constraints are

$$
\varphi=\varphi_0+\omega t,
\qquad \dot\varphi=\omega,
\qquad z=\alpha\rho^2,
\qquad \dot z=2\alpha\rho\dot\rho.
$$

Thus $\rho$ is the remaining independent generalized coordinate. The speed in the inertial frame is

$$
\begin{aligned}
v^2
&=\dot\rho^2+\rho^2\dot\varphi^2+\dot z^2\\
&=\dot\rho^2+\rho^2\omega^2+(2\alpha\rho\dot\rho)^2\\
&=(1+4\alpha^2\rho^2)\dot\rho^2+\rho^2\omega^2.
\end{aligned}
$$

The potential energy and Lagrangian are

$$
U=mgz=mg\alpha\rho^2,
$$

$$
\boxed{
L=\frac12m\left[(1+4\alpha^2\rho^2)\dot\rho^2
+\rho^2\omega^2\right]-mg\alpha\rho^2.
}
$$

Does the normal force do work on the bead? We return to this question in Section 4.

------

### 2.2 Equation of Motion

*Source: pp. 3–4.*

The Euler–Lagrange equation is

$$
\frac{\partial L}{\partial\rho}
-\frac{d}{dt}\left(\frac{\partial L}{\partial\dot\rho}\right)=0.
$$

We have

$$
\frac{\partial L}{\partial\rho}
=m\left(4\alpha^2\rho\dot\rho^2+\rho\omega^2-2g\alpha\rho\right),
$$

$$
\frac{\partial L}{\partial\dot\rho}
=m(1+4\alpha^2\rho^2)\dot\rho,
$$

and hence

$$
\frac{d}{dt}\left(\frac{\partial L}{\partial\dot\rho}\right)
=m\left[(1+4\alpha^2\rho^2)\ddot\rho
+8\alpha^2\rho\dot\rho^2\right].
$$

The resulting second-order differential equation is

$$
\boxed{
(1+4\alpha^2\rho^2)\ddot\rho
+4\alpha^2\rho\dot\rho^2+(2g\alpha-\omega^2)\rho=0.
}
$$

------

### 2.3 Hamiltonian and Mechanical Energy

*Source: p. 4.*

The reduced Lagrangian has no explicit time dependence, so $H$ is conserved. The conjugate momentum is

$$
p_\rho=\frac{\partial L}{\partial\dot\rho}
=m(1+4\alpha^2\rho^2)\dot\rho.
$$

Therefore

$$
\begin{aligned}
H&=p_\rho\dot\rho-L\\
&=m(1+4\alpha^2\rho^2)\dot\rho^2
-\frac12m\left[(1+4\alpha^2\rho^2)\dot\rho^2+\rho^2\omega^2\right]
+mg\alpha\rho^2\\
&=\frac12m\left[(1+4\alpha^2\rho^2)\dot\rho^2-\rho^2\omega^2\right]
+mg\alpha\rho^2.
\end{aligned}
$$

The mechanical energy in the inertial frame is

$$
E=T+U
=\frac12m\left[(1+4\alpha^2\rho^2)\dot\rho^2+\rho^2\omega^2\right]
+mg\alpha\rho^2.
$$

Consequently,

$$
\boxed{H-E=-m\rho^2\omega^2.}
$$

In this example the conserved Hamiltonian is generally not the bead's mechanical energy.

> **Notation correction (p. 4).** The handwritten product in the definition of $H$ has a subscript resembling $p_\alpha$. The momentum used throughout the calculation is $p_\rho$.

> **Added phase-space form.** Eliminating the velocity gives
>
> $$
> H(\rho,p_\rho)=\frac{p_\rho^2}{2m(1+4\alpha^2\rho^2)}
> +\frac12m(2g\alpha-\omega^2)\rho^2.
> $$

------

### 2.4 Effective Potential and Critical Angular Velocity

*Source: p. 5.*

We can write

$$
H=\frac12m(1+4\alpha^2\rho^2)\dot\rho^2+U_{\mathrm{eff}}(\rho),
$$

where the **effective potential (有效势)** is

$$
\boxed{
U_{\mathrm{eff}}(\rho)
=-\frac12m\rho^2\omega^2+mg\alpha\rho^2
=\frac12m\rho^2(2g\alpha-\omega^2).
}
$$

Define the **critical angular velocity (临界角速度)**

$$
\boxed{\omega_{\mathrm{crit}}=\sqrt{2g\alpha}.}
$$

For nonnegative $\omega$ and $\rho>0$:

- If $\omega<\omega_{\mathrm{crit}}$, then $2g\alpha>\omega^2$ and $U_{\mathrm{eff}}>0$.
- If $\omega=\omega_{\mathrm{crit}}$, then $U_{\mathrm{eff}}=0$ for every $\rho$.
- If $\omega>\omega_{\mathrm{crit}}$, then $2g\alpha<\omega^2$ and $U_{\mathrm{eff}}<0$.

![Effective potential curves below, at, and above the critical angular speed.](HamiltonianMechanicsImage/generated/rotating-effective-potential.png)
**Figure 2:** The three effective-potential regimes from p. 5. The plot uses $\omega/\omega_{\mathrm{crit}}=0.6,1,1.3$ as representative values and a dimensionless radial coordinate.

> **Clarification.** The origin is a potential minimum below the critical speed and a maximum above it; at the critical speed the effective potential is flat. At $\rho=0$, all three potentials are zero. A signed coordinate along the complete parabola can be used to follow a bead through the vertex, where the cylindrical radius alone is not a smooth coordinate.

------

## 3. When Does the Hamiltonian Equal the Energy?

### 3.1 Time-Dependent Coordinates

*Source: p. 6.*

Assume $L=T-V$, with only $T$ depending on generalized velocities. Then

$$
H=\dot q_k\frac{\partial L}{\partial\dot q_k}-L
=\dot q_k\frac{\partial T}{\partial\dot q_k}-T+V.
$$

Let $\boldsymbol r(q_k,t)$ be the position of a particle, measured from an origin fixed in an inertial frame. Its velocity is

$$
\boldsymbol v=\frac{d\boldsymbol r}{dt}
=\frac{\partial\boldsymbol r}{\partial q_\ell}\dot q_\ell
+\frac{\partial\boldsymbol r}{\partial t}.
$$

Expanding its kinetic energy,

$$
\begin{aligned}
T=\frac12m\boldsymbol v\cdot\boldsymbol v
=\frac m2\Bigg[
&\frac{\partial\boldsymbol r}{\partial t}\cdot
\frac{\partial\boldsymbol r}{\partial t}
+2\frac{\partial\boldsymbol r}{\partial q_\ell}\dot q_\ell\cdot
\frac{\partial\boldsymbol r}{\partial t}\\
&+\left(\frac{\partial\boldsymbol r}{\partial q_\ell}\dot q_\ell\right)
\cdot\left(\frac{\partial\boldsymbol r}{\partial q_j}\dot q_j\right)
\Bigg].
\end{aligned}
$$

Here $j$ is a coordinate index; $m$ denotes the particle's mass.

------

### 3.2 Differentiating the Kinetic Energy

*Source: pp. 7–8.*

The partial derivative $\partial\boldsymbol r/\partial t$ does not depend on $\dot q_k$. Differentiating the linear term gives

$$
\frac{\partial}{\partial\dot q_k}
\left[
2\frac{\partial\boldsymbol r}{\partial q_\ell}\dot q_\ell\cdot
\frac{\partial\boldsymbol r}{\partial t}
\right]
=2\frac{\partial\boldsymbol r}{\partial q_k}\cdot
\frac{\partial\boldsymbol r}{\partial t}.
$$

Differentiating the quadratic term gives two contributions:

$$
\begin{aligned}
\frac{\partial}{\partial\dot q_k}
\left[
\left(\frac{\partial\boldsymbol r}{\partial q_\ell}\dot q_\ell\right)
\cdot\left(\frac{\partial\boldsymbol r}{\partial q_j}\dot q_j\right)
\right]
&=\frac{\partial\boldsymbol r}{\partial q_k}\cdot
\frac{\partial\boldsymbol r}{\partial q_j}\dot q_j\\
&\quad+\frac{\partial\boldsymbol r}{\partial q_\ell}\dot q_\ell\cdot
\frac{\partial\boldsymbol r}{\partial q_k}.
\end{aligned}
$$

Renaming the summed indices and combining terms,

$$
\frac{\partial T}{\partial\dot q_k}
=m\left[
\frac{\partial\boldsymbol r}{\partial t}\cdot
\frac{\partial\boldsymbol r}{\partial q_k}
+\frac{\partial\boldsymbol r}{\partial q_k}\cdot
\frac{\partial\boldsymbol r}{\partial q_\ell}\dot q_\ell
\right].
$$

Multiplying by $\dot q_k$ and summing,

$$
\dot q_k\frac{\partial T}{\partial\dot q_k}
=m\left[
\frac{\partial\boldsymbol r}{\partial t}\cdot
\frac{\partial\boldsymbol r}{\partial q_k}\dot q_k
+\left(\frac{\partial\boldsymbol r}{\partial q_k}\dot q_k\right)\cdot
\left(\frac{\partial\boldsymbol r}{\partial q_\ell}\dot q_\ell\right)
\right].
$$

Comparing this with the expansion of $2T$, we find

$$
\begin{aligned}
\dot q_k\frac{\partial T}{\partial\dot q_k}
&=2T-m\frac{\partial\boldsymbol r}{\partial t}\cdot
\frac{\partial\boldsymbol r}{\partial t}
-m\frac{\partial\boldsymbol r}{\partial t}\cdot
\frac{\partial\boldsymbol r}{\partial q_\ell}\dot q_\ell\\
&=2T-m\frac{\partial\boldsymbol r}{\partial t}\cdot
\left(\frac{\partial\boldsymbol r}{\partial t}
+\frac{\partial\boldsymbol r}{\partial q_\ell}\dot q_\ell\right)\\
&=2T-m\frac{\partial\boldsymbol r}{\partial t}\cdot
\frac{d\boldsymbol r}{dt}.
\end{aligned}
$$

------

### 3.3 General Relation Between Hamiltonian and Energy

*Source: p. 8.*

Substitution into the Hamiltonian gives

$$
\begin{aligned}
H
&=\dot q_k\frac{\partial T}{\partial\dot q_k}-T+V\\
&=T+V-m\frac{\partial\boldsymbol r}{\partial t}\cdot
\frac{d\boldsymbol r}{dt}\\
&=E-\boldsymbol P\cdot\frac{\partial\boldsymbol r}{\partial t},
\end{aligned}
$$

where $\boldsymbol P=m\boldsymbol v$ is the ordinary momentum in the chosen inertial frame. We use a capital $\boldsymbol P$ to distinguish it from the generalized momenta $p_k$.

$$
\boxed{H=E-\boldsymbol P\cdot\frac{\partial\boldsymbol r}{\partial t}.}
$$

If $\partial\boldsymbol r/\partial t=0$, then $H=E$. Moving constraints generally make $\partial\boldsymbol r/\partial t$ nonzero and can make $H\ne E$.

> **Clarification.** The original last sentence states the latter implication categorically. The precise condition is the nonzero dot product in the boxed formula: a nonzero $\partial\boldsymbol r/\partial t$ does not alone force $H\ne E$ at every state. This derivation assumes a velocity-independent potential and the ordinary nonrelativistic kinetic energy. For several particles, sum the correction over particles.

------

## 4. Work Done by the Rotating Wire

### 4.1 Direct Evaluation of the Energy Difference

*Source: p. 9.*

Set $\varphi_0=0$ without loss of generality. For the rotating parabola,

$$
\boldsymbol r=(x,y,z)
=(\rho\cos\omega t,\rho\sin\omega t,\alpha\rho^2).
$$

Holding $\rho$ fixed,

$$
\frac{\partial\boldsymbol r}{\partial t}
=(-\rho\omega\sin\omega t,\rho\omega\cos\omega t,0).
$$

Along the actual motion,

$$
\frac{d\boldsymbol r}{dt}
=(\dot\rho\cos\omega t-\rho\omega\sin\omega t,
\dot\rho\sin\omega t+\rho\omega\cos\omega t,
2\alpha\rho\dot\rho).
$$

Their scalar product is

$$
\begin{aligned}
\frac{\partial\boldsymbol r}{\partial t}\cdot\frac{d\boldsymbol r}{dt}
&=-\rho\dot\rho\omega\sin\omega t\cos\omega t
+\rho^2\omega^2\sin^2\omega t\\
&\quad+\rho\dot\rho\omega\cos\omega t\sin\omega t
+\rho^2\omega^2\cos^2\omega t\\
&=\rho^2\omega^2.
\end{aligned}
$$

Thus

$$
\boxed{H=E-m\rho^2\omega^2,}
$$

in agreement with the direct Legendre transform.

> **Notation correction (p. 9).** The last component of the handwritten position vector appears as $\alpha r^2$; the constraint and all subsequent calculations require $\alpha\rho^2$.

------

### 4.2 Torque and Power

*Source: p. 10.*

The wire exerts an azimuthal force $F_\varphi$ on the bead. This force is tangential to a circle about the rotation axis; it is not friction along the wire. Its power is

$$
\frac{dW}{dt}=F_\varphi\frac{ds}{dt}
=F_\varphi\omega\rho.
$$

The torque about the vertical axis is

$$
\tau_z=\rho F_\varphi=\frac{d\ell_z}{dt},
\qquad \ell_z=m\rho^2\omega.
$$

We denote angular momentum by $\ell_z$ to avoid confusing it with the Lagrangian $L$. Hence

$$
\frac{dW}{dt}
=\omega\frac{d(m\rho^2\omega)}{dt}
=\frac{d}{dt}(m\rho^2\omega^2),
$$

because $\omega$ is constant. Integrating from a reference time $t_0$ gives

$$
\boxed{
W(t)-W(t_0)
=m\omega^2\left[\rho(t)^2-\rho(t_0)^2\right].
}
$$

The bead's energy changes by this work while $H$ remains constant. The normal force can therefore do work in the inertial frame even though there is no friction along the wire.

> **Transcription clarification (pp. 9–10).** The original writes $W=m\rho^2\omega^2$ and identifies $E-H$ with work. This is valid after choosing the corresponding integration constant. Work over a specified interval is the difference shown above; $E-H$ itself is a state-dependent energy term.

------

## 5. The Lesson of Constraints

*Source: pp. 11–12; original heading: “The Moral of Constraints.”*

1. **Identify the degrees of freedom.** Determine the freedom of each particle consistent with the constraints, and choose appropriate generalized coordinates $q_k$.
2. **Find the kinetic energy.** Write $v^2$ in convenient coordinates in an inertial frame, and then re-express it in the generalized coordinates and velocities, $v^2=v^2(q_k,\dot q_k,t)$. Construct the total kinetic energy $T$.
3. **Find the potential energy.** Write the total potential as $U=U(q_k,t)$.
4. **Construct the Lagrangian.** Set $L=T-U$.
5. **Identify cyclic coordinates (循环坐标).** If $q_\ell$ is absent from $L$, its conjugate momentum $p_\ell=\partial L/\partial\dot q_\ell$ is conserved.
6. **Check explicit time dependence.** If $L$ has no explicit time dependence, $H=p_k\dot q_k-L$ is conserved, providing another **first integral of motion (运动第一积分)**.
7. **Use the remaining equations of motion.** If the identified first integrals do not suffice to determine the motion, use the necessary Euler–Lagrange equations as well:

$$
\boxed{
\frac{\partial L}{\partial q_k}
-\frac{d}{dt}\left(\frac{\partial L}{\partial\dot q_k}\right)=0.
}
$$
