# Hamiltonian Mechanics C

**Source:** [10HamiltonianMechanics-C.pdf](10HamiltonianMechanics-C.pdf), pp. 1–9.

> **Transcription note.** Visually transcribed from all nine handwritten pages. The original language, topics, and derivations are retained, with explicit notes for substantive corrections and additions. Figures are redrawn with [Python](HamiltonianMechanicsImage/make_figures.py). The script also implements the Runge–Kutta calculation suggested on p. 8.

## Table of Contents

1. [Hamilton's General Equation of Motion](#1-hamiltons-general-equation-of-motion)
   - [1.1 Evolution of a Phase-Space Function](#11-evolution-of-a-phase-space-function)
   - [1.2 Poisson Brackets](#12-poisson-brackets)
   - [1.3 The Hamiltonian Generates Time Evolution](#13-the-hamiltonian-generates-time-evolution)
   - [1.4 Connection with Quantum Mechanics](#14-connection-with-quantum-mechanics)
   - [1.5 Explicit Time Dependence and Advantages](#15-explicit-time-dependence-and-advantages)
2. [Flow in Phase Space](#2-flow-in-phase-space)
3. [The Simple Harmonic Oscillator](#3-the-simple-harmonic-oscillator)
4. [A Bead on a Parabolic Wire](#4-a-bead-on-a-parabolic-wire)
   - [4.1 Lagrangian and Hamiltonian](#41-lagrangian-and-hamiltonian)
   - [4.2 Hamilton's Equations and Phase Portrait](#42-hamiltons-equations-and-phase-portrait)
   - [4.3 Numerical Integration](#43-numerical-integration)
5. [A Differential Derivation of Hamilton's Equations](#5-a-differential-derivation-of-hamiltons-equations)

---

## 1. Hamilton's General Equation of Motion

### 1.1 Evolution of a Phase-Space Function

*Source: p. 1.*

Quantities such as kinetic energy, and microscopic quantities used to describe temperature, can be expressed in terms of coordinates $q_i$ and momenta $p_i$. How can we calculate the time evolution of a general function $F(q,p)$?

For an object moving in one dimension,

$$
F=F(q(t),p(t)).
$$

The chain rule gives

$$
\begin{aligned}
\frac{dF}{dt}
&=\frac{\partial F}{\partial q}\frac{dq}{dt}
+\frac{\partial F}{\partial p}\frac{dp}{dt}\\
&=\frac{\partial F}{\partial q}\frac{\partial H}{\partial p}
-\frac{\partial F}{\partial p}\frac{\partial H}{\partial q}.
\end{aligned}
$$

The time evolution of any such phase-space function is completely determined by the Hamiltonian $H$.

> **Clarification.** The original motivation lists “temperature and kinetic energy.” Thermodynamic temperature is ordinarily an ensemble property; instantaneous kinetic-energy functions can be used in microscopic estimators of temperature.

------

### 1.2 Poisson Brackets

*Source: p. 2.*

We introduce the **Poisson bracket (泊松括号)** of two phase-space functions $A(q,p)$ and $B(q,p)$:

$$
\boxed{
\{A,B\}=\frac{\partial A}{\partial q}\frac{\partial B}{\partial p}
-\frac{\partial A}{\partial p}\frac{\partial B}{\partial q}.
}
$$

The evolution equation becomes

$$
\boxed{\frac{dF}{dt}=\{F,H\}.}
$$

This is Hamilton's equation of motion for a general phase-space function with no explicit time dependence. In particular,

$$
\begin{aligned}
\frac{dq}{dt}=\{q,H\}
&=\frac{\partial q}{\partial q}\frac{\partial H}{\partial p}
-\frac{\partial q}{\partial p}\frac{\partial H}{\partial q}
=\frac{\partial H}{\partial p},\\
\frac{dp}{dt}=\{p,H\}
&=\frac{\partial p}{\partial q}\frac{\partial H}{\partial p}
-\frac{\partial p}{\partial p}\frac{\partial H}{\partial q}
=-\frac{\partial H}{\partial q}.
\end{aligned}
$$

> **Added generalization.** For $N$ degrees of freedom, the bracket is
>
> $$
> \{A,B\}=\sum_{i=1}^{N}
> \left(\frac{\partial A}{\partial q_i}\frac{\partial B}{\partial p_i}
> -\frac{\partial A}{\partial p_i}\frac{\partial B}{\partial q_i}\right).
> $$

------

### 1.3 The Hamiltonian Generates Time Evolution

*Source: p. 3.*

The differential form is

$$
dF=\{F,H\}\,dt.
$$

Over a short time interval,

$$
\Delta F=\{F,H\}\Delta t+O((\Delta t)^2).
$$

The left side measures how much $F$ changes, and the bracket gives its instantaneous rate of change. We can view $\{\,\cdot\,,H\}$ as an operator that takes any phase-space function $F$ and returns its rate of time evolution.

**The Hamiltonian generates time evolution in phase space.**

> **Transcription clarification (p. 3).** The handwritten finite-increment formula omits the higher-order term. It is a first-order relation unless the rate remains constant throughout the interval.

------

### 1.4 Connection with Quantum Mechanics

*Source: pp. 3–4.*

In quantum mechanics, the analogous relation is the **Heisenberg equation (海森堡运动方程)**. With

$$
[\widehat F,\widehat H]
=\widehat F\widehat H-\widehat H\widehat F,
$$

the **commutator (对易子)**, the equation for an operator with no explicit time dependence is

$$
\boxed{
\frac{d\widehat F}{dt}
=\frac{1}{i\hbar}[\widehat F,\widehat H]
=\frac{i}{\hbar}[\widehat H,\widehat F].
}
$$

The corresponding formal replacement is

$$
\{F,H\}\quad\longrightarrow\quad
\frac{1}{i\hbar}[\widehat F,\widehat H].
$$

> **Transcription correction (pp. 3–4).** The original p. 3 writes $+(i/\hbar)[\widehat F,\widehat H]$, but p. 4 defines the commutator in the order shown above. With that definition the coefficient must be $1/(i\hbar)=-i/\hbar$, or the commutator order must be reversed. The replacement rule on p. 4 is also written schematically without the factor $1/(i\hbar)$; it is included here. This is a formal correspondence, not a prescription that resolves all operator-ordering questions.

------

### 1.5 Explicit Time Dependence and Advantages

*Source: pp. 4–5.*

If $F$ also depends explicitly on time, the chain rule gives

$$
\boxed{
\frac{d}{dt}F(q,p,t)=\{F,H\}+\frac{\partial F}{\partial t}.
}
$$

The notes list three advantages of Hamilton's equations:

1. They give insight into motion in phase space without requiring an explicit solution of every differential equation.
2. Their first-order form is convenient for numerical solutions and computer implementation.
3. They provide a natural bridge from classical to quantum mechanics.

------

## 2. Flow in Phase Space

*Source: p. 5.*

An evolving state traces a smooth curve in phase space. For $N$ degrees of freedom, the velocity of a phase-space point is

$$
\begin{aligned}
(\dot q_1,\dot p_1,\dot q_2,\dot p_2,\ldots,\dot q_N,\dot p_N)
=\left(
\frac{\partial H}{\partial p_1},-\frac{\partial H}{\partial q_1},
\frac{\partial H}{\partial p_2},-\frac{\partial H}{\partial q_2},
\ldots,
\frac{\partial H}{\partial p_N},-\frac{\partial H}{\partial q_N}
\right).
\end{aligned}
$$

This is a $2N$-dimensional vector field.

![Several smooth phase-space trajectories with distinct initial points and arrows showing the direction of evolution.](HamiltonianMechanicsImage/generated/phase-space-flow.png)
**Figure 1:** Smooth trajectories and their initial conditions, redrawn from the conceptual figure on p. 5. The leader arrows identify different initial states; they are not physical trajectories from one common initial state. The curves illustrate Hamiltonian flow and do not encode a specific example from the original page.

> **Clarification.** The handwritten description says the evolution is “almost a gradient flow.” In canonical coordinates it is a symplectic rotation of the gradient, $\dot z=J\nabla H$, where $z=(q_1,p_1,\ldots,q_N,p_N)$ and $J$ has $2\times2$ blocks $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$. For an autonomous Hamiltonian, the flow follows constant-$H$ surfaces rather than moving up or down $H$.

------

## 3. The Simple Harmonic Oscillator

*Source: p. 6.*

For a **simple harmonic oscillator (简谐振子)**,

$$
H(q,p)=\frac{p^2}{2m}+\frac12kq^2,
\qquad m>0,\quad k>0.
$$

Hamilton's equations are

$$
\boxed{
\dot q=\frac{\partial H}{\partial p}=\frac{p}{m},
\qquad
\dot p=-\frac{\partial H}{\partial q}=-kq.
}
$$

There is no explicit time dependence, so $H$ is constant along each trajectory. For a fixed value $H=E>0$,

$$
\boxed{\frac{p^2}{2mE}+\frac{q^2}{2E/k}=1.}
$$

These contours are ellipses with semiaxes

$$
q_{\max}=\sqrt{\frac{2E}{k}},
\qquad
p_{\max}=\sqrt{2mE}.
$$

![Clockwise elliptical trajectories of a harmonic oscillator, with coordinate and momentum intercepts.](HamiltonianMechanicsImage/generated/harmonic-oscillator-phase.png)
**Figure 2:** The closed, bounded constant-energy contours from p. 6. With $q$ horizontal and $p$ vertical, motion is clockwise: at the right turning point, $\dot q=0$ and $\dot p<0$. The lower intercept is $-\sqrt{2mE}$.

This phase portrait provides a quick view of the dynamics for all initial conditions.

> **Transcription correction (p. 6).** The page again writes $dH/dt=\partial L/\partial t=0$. The general relation has a minus sign, $dH/dt=-\partial L/\partial t$, as established in [Part B](09HamiltonianMechanics-B.md). Both sides vanish for this oscillator. The original lower momentum-intercept label gives only its magnitude; the plotted negative intercept is labeled with its sign here.

------

## 4. A Bead on a Parabolic Wire

### 4.1 Lagrangian and Hamiltonian

*Source: p. 7.*

A bead of mass $m$ moves without friction on a fixed parabolic wire in a vertical plane:

$$
y=\frac{x^2}{2}.
$$

![A bead on the fixed parabola y equals x squared over two with gravity pointing downward.](HamiltonianMechanicsImage/generated/fixed-parabolic-wire.png)
**Figure 3:** The setup from p. 7. The wire is stationary, in contrast with the rotating example in Part B.

> **Units clarification.** The original uses $y=x^2/2$ with its geometric length scale implicit. Dimensionally one may write $y=x^2/(2a)$, where $a$ is a fixed length, and then measure lengths in units of $a$. We retain the original convention below; the numerical figure uses $a=m=g=1$ in the corresponding units.

Start with

$$
L=\frac12m(\dot x^2+\dot y^2)-mgy.
$$

Since $\dot y=x\dot x$,

$$
\begin{aligned}
L
&=\frac12m(\dot x^2+x^2\dot x^2)-\frac12mgx^2\\
&=\frac12m(1+x^2)\dot x^2-\frac12mgx^2.
\end{aligned}
$$

The conjugate momentum is

$$
p_x=\frac{\partial L}{\partial\dot x}=m(1+x^2)\dot x,
\qquad
\dot x=\frac{p_x}{m(1+x^2)}.
$$

Thus

$$
\boxed{
H=\dot x\,p_x-L
=\frac{p_x^2}{2m(1+x^2)}+\frac12mgx^2.
}
$$

Since $\partial L/\partial t=0$, $H$ is conserved. The constraint is stationary, so $H$ is also the mechanical energy.

------

### 4.2 Hamilton's Equations and Phase Portrait

*Source: p. 8.*

The equations are

$$
\boxed{
\begin{aligned}
\dot x&=\frac{p_x}{m(1+x^2)},\\
\dot p_x&=-mgx+\frac{x p_x^2}{m(1+x^2)^2}.
\end{aligned}
}
$$

![Hamiltonian vector field and a closed pinched phase-space trajectory for a bead on a fixed parabola.](HamiltonianMechanicsImage/generated/parabolic-bead-phase.png)
**Figure 4:** The phase portrait from p. 8, computed from the displayed Hamiltonian. The origin is a stable equilibrium; the highlighted energy contour is closed and traversed clockwise. The labels $p_{\min}^{(+)}$ and $p_{\max}^{(+)}$ refer to local extrema on the positive-momentum branch, not to the signed minimum over the whole orbit.

> **Added explanation of the plotted contour.** At fixed $H=E$,
>
> $$
> p_x=\pm\sqrt{2m(1+x^2)\left(E-\frac12mgx^2\right)},
> \qquad |x|\le\sqrt{\frac{2E}{mg}}.
> $$
>
> Hence $x_{\min}=-\sqrt{2E/(mg)}$ and $x_{\max}=\sqrt{2E/(mg)}$. When $E>mg/2$ in the original length convention, the positive branch has a local minimum at $x=0$ and maxima at $x^2=E/(mg)-1/2$. This produces the pinched contour shown in the source. The generated plot uses $m=g=1$, $E=2$.

------

### 4.3 Numerical Integration

*Source: p. 8; implementation supplied with this transcription.*

The original notes propose coding the two first-order differential equations with a **Runge–Kutta method (龙格–库塔法)**. The accompanying script implements the classical fourth-order scheme for $z=(x,p_x)$ and $\dot z=f(z)$:

$$
\begin{aligned}
k_1&=f(z_n),\\
k_2&=f(z_n+\tfrac12\Delta t\,k_1),\\
k_3&=f(z_n+\tfrac12\Delta t\,k_2),\\
k_4&=f(z_n+\Delta t\,k_3),\\
z_{n+1}&=z_n+\frac{\Delta t}{6}(k_1+2k_2+2k_3+k_4).
\end{aligned}
$$

The numerical trajectory is overlaid on the analytic energy contour in Figure 4. The script checks the conservation error in $H$ and repeats the integration with half the step size to check convergence. See the [figure guide](HamiltonianMechanicsImage/README.md) for execution instructions and parameters.

------

## 5. A Differential Derivation of Hamilton's Equations

*Source: p. 9.*

A different derivation starts from

$$
H=\dot q_kp_k-L(q_i,\dot q_i,t),
$$

with repeated indices summed. Its differential is

$$
dH=\dot q_k\,dp_k+p_k\,d\dot q_k
-\frac{\partial L}{\partial q_k}dq_k
-\frac{\partial L}{\partial\dot q_k}d\dot q_k
-\frac{\partial L}{\partial t}dt.
$$

The momentum definition $p_k=\partial L/\partial\dot q_k$ cancels the two $d\dot q_k$ terms. The Euler–Lagrange equations give

$$
\frac{\partial L}{\partial q_k}
=\frac{d}{dt}\left(\frac{\partial L}{\partial\dot q_k}\right)
=\dot p_k.
$$

Thus, along the dynamics,

$$
dH=\dot q_k\,dp_k-\dot p_k\,dq_k
-\frac{\partial L}{\partial t}dt.
$$

On the other hand, since $H=H(q_i,p_i,t)$,

$$
dH=\frac{\partial H}{\partial q_k}dq_k
+\frac{\partial H}{\partial p_k}dp_k
+\frac{\partial H}{\partial t}dt.
$$

The variables $q_i,p_i,t$ are independent. Comparing coefficients yields

$$
\boxed{
\dot q_k=\frac{\partial H}{\partial p_k},
\qquad
\dot p_k=-\frac{\partial H}{\partial q_k},
\qquad
\frac{\partial H}{\partial t}=-\frac{\partial L}{\partial t}.
}
$$

The final relation is a mathematical identity of the Legendre transform: on the left we hold $(q,p)$ fixed; on the right we hold $(q,\dot q)$ fixed, then evaluate at the corresponding velocity.

> **Clarification.** Along a solution, Hamilton's equations also give $dH/dt=\{H,H\}+\partial H/\partial t=\partial H/\partial t$. Together with the last identity, this recovers $dH/dt=-\partial L/\partial t$.
