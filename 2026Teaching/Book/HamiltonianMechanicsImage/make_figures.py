"""Redraw all nine figures in Hamiltonian Mechanics A–C using NumPy/Matplotlib.

Run: python HamiltonianMechanicsImage/make_figures.py
Outputs are relative to this script, independent of the working directory.
The original PDFs are never modified. PNG and vector PDF are generated.
"""
from pathlib import Path
import argparse
import json
import os
import tempfile

os.environ.setdefault("MPLCONFIGDIR", str(Path(tempfile.gettempdir()) / "hamiltonian-mpl"))
os.environ.setdefault("XDG_CACHE_HOME", str(Path(tempfile.gettempdir()) / "hamiltonian-cache"))
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, FancyArrowPatch

OUT = Path(__file__).resolve().parent / "generated"
BLUE, ORANGE, GRAY, GREEN = "#2369a1", "#c35f17", "#697586", "#287b59"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 11,
    "mathtext.fontset": "dejavusans", "savefig.facecolor": "white",
    "axes.spines.top": False, "axes.spines.right": False,
})


def save(fig, name):
    OUT.mkdir(parents=True, exist_ok=True)
    for ext in ("png", "pdf"):
        fig.savefig(OUT / f"{name}.{ext}", dpi=190, bbox_inches="tight")
    plt.close(fig)
    print(name)


def arrow(ax, start, end, color=GRAY, **kwargs):
    ax.annotate("", xy=end, xytext=start,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=1.5, **kwargs))


def curve_arrows(ax, x, y, fractions=(.15, .45, .75), color=BLUE):
    """Arrows follow increasing sample index (the physical time direction)."""
    for frac in fractions:
        i = min(int(frac * (len(x) - 1)), len(x) - 10)
        arrow(ax, (x[i], y[i]), (x[i + 8], y[i + 8]), color)


def axes_at_zero(ax, xlabel, ylabel):
    ax.axhline(0, color=GRAY, lw=.8, zorder=0)
    ax.axvline(0, color=GRAY, lw=.8, zorder=0)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.grid(alpha=.12)


def phase_space_states():
    """A p. 2: complete microstates map to points; fluid volume is preserved."""
    fig, ax = plt.subplots(figsize=(10, 5.5), layout="constrained")
    ax.set(xlim=(0, 10), ylim=(0, 5.5))
    ax.axis("off")
    state_points = [(4.25, 4.0), (4.45, 3.05), (4.1, 2.1)]
    colors = [BLUE, ORANGE, GREEN]
    for i, (y, col, dest) in enumerate(zip([3.9, 2.25, .6], colors, state_points)):
        ax.add_patch(Rectangle((.3, y), 1.35, 1.1, ec=col, fc="white", lw=1.6))
        for j, (dx, dy) in enumerate([(.25, .25), (.85, .35), (.4, .8)]):
            x0, y0 = .3 + dx, y + dy
            ax.plot(x0, y0, "o", color=col, ms=5)
            angle = .55 + .7 * ((i + j) % 3)
            arrow(ax, (x0, y0), (x0 + .35 * np.cos(angle), y0 + .25 * np.sin(angle)), col)
        ax.add_patch(FancyArrowPatch((1.7, y + .55), dest,
                     connectionstyle="arc3,rad=-.12", arrowstyle="-|>",
                     mutation_scale=14, color=col, lw=1.4))
        ax.plot(*dest, "o", color=col, ms=7)
    ax.text(.3, 5.25, "Positions and momenta", weight="bold")
    # Perspective box is only a schematic of a high-dimensional space.
    ax.add_patch(Rectangle((3.8, 1.45), 4.5, 3.3, fill=False, ec=GRAY, lw=1.2))
    for xs, ys in [([3.8, 4.65, 9.15, 8.3], [4.75, 5.25, 5.25, 4.75]),
                   ([8.3, 9.15, 9.15, 8.3], [4.75, 5.25, 1.95, 1.45])]:
        ax.plot(xs, ys, color=GRAY, lw=1.2)
    ax.text(6.1, 4.4, "Phase space", ha="center", weight="bold")
    # A unit-determinant shear models incompressibility in a canonical plane.
    initial = np.array([[-.45, -.3], [.45, -.3], [.45, .3], [-.45, .3]])
    shear = np.array([[1., .85], [0., 1.]])
    final = initial @ shear.T
    for vertices, shift, col in [(initial, [5.5, 2.65], BLUE), (final, [7.3, 2.65], GREEN)]:
        ax.add_patch(Polygon(vertices + shift, closed=True, fc=col, ec=col, alpha=.25))
    arrow(ax, (6.1, 2.65), (6.6, 2.65), GRAY)
    ax.text(6.4, 1.8, "Equal phase-space volume", ha="center")
    ax.text(6.4, .7, "Incompressible probability fluid\n(schematic)", ha="center")
    assert np.isclose(np.linalg.det(shear), 1.)
    save(fig, "phase-space-states")


def action_variation():
    """A p. 6: an oscillator path and independent endpoint-zero variations."""
    fig = plt.figure(figsize=(9, 6), layout="constrained")
    ax = fig.add_subplot(111, projection="3d")
    t = np.linspace(0, 1, 300)
    q, p = np.cos(1.3 * t), -np.sin(1.3 * t)
    eps = .22 * np.sin(np.pi * t)
    eps_p = .17 * np.sin(2 * np.pi * t)
    ax.plot(t, q, p, color=BLUE, lw=2.3, label=r"$(q(t),p(t))$")
    ax.plot(t, q + eps, p + eps_p, color=ORANGE, lw=2, ls="--",
            label=r"$(q+\epsilon,\ p+\widetilde\epsilon)$")
    for i, label in [(0, r"$t_i$"), (-1, r"$t_f$")]:
        ax.scatter(t[i], q[i], p[i], color="black", s=30)
        ax.text(t[i], q[i], p[i] + .07, label)
    ax.set(xlabel="$t$", ylabel="$q$", zlabel="$p$")
    ax.set_title("Independent variations of a phase-space path")
    ax.view_init(elev=23, azim=-55)
    ax.legend(loc="upper left", fontsize=10)
    save(fig, "action-variation")


def variational_routes():
    """A p. 8: the two variational routes in the original boxed diagram."""
    fig, ax = plt.subplots(figsize=(11, 4.8), layout="constrained")
    ax.set(xlim=(0, 10), ylim=(0, 4.5))
    ax.axis("off")
    boxes = [
        (2.2, 3.6, "$S[q]=\\int L\\,dt$"),
        (7.8, 3.6, "$S[q,p]=\\int(p\\dot q-H)\\,dt$"),
        (2.2, .9, "Euler–Lagrange equation\n" + r"$\frac{d}{dt}\frac{\partial L}{\partial\dot q}=\frac{\partial L}{\partial q}$"),
        (7.8, .9, "Hamilton's equations\n" + r"$\dot q=H_p,\quad\dot p=-H_q$"),
    ]
    for x, y, label in boxes:
        ax.text(x, y, label, ha="center", va="center", fontsize=14,
                bbox=dict(boxstyle="round,pad=.6", fc="#edf3f9", ec=BLUE))
    for y in [3.6, .9]:
        arrow(ax, (4.0, y), (5.9, y), BLUE)
        ax.text(5, y + .45, r"$\dot q\ \longrightarrow\ p$", ha="center")
    for x in [2.2, 7.8]:
        arrow(ax, (x, 3.05), (x, 1.65), GRAY)
        ax.text(x + .15, 2.3, "stationary action", fontsize=11)
    save(fig, "variational-routes")


def rotating_parabolic_wire():
    """B p. 2: perspective geometry of z=alpha*rho^2 at fixed azimuth."""
    fig = plt.figure(figsize=(8, 6.5), layout="constrained")
    ax = fig.add_subplot(111, projection="3d")
    alpha, phi = .55, .65
    s = np.linspace(-1.8, 1.8, 300)
    ax.plot(s * np.cos(phi), s * np.sin(phi), alpha * s**2, color=BLUE, lw=3)
    rho = 1.22
    bx, by, bz = rho * np.cos(phi), rho * np.sin(phi), alpha * rho**2
    ax.scatter(bx, by, bz, s=100, color=ORANGE, depthshade=False)
    ax.text(bx + .12, by, bz, "$m$")
    ax.plot([0, bx], [0, by], [0, 0], "--", color=GRAY)
    ax.plot([bx, bx], [by, by], [0, bz], ":", color=GRAY)
    ax.text(bx * .5, by * .5, -.13, r"$\rho$")
    ax.quiver(bx, by, bz, 0, 0, -.42, color=ORANGE, arrow_length_ratio=.22)
    ax.text(bx + .08, by, bz - .5, "$g$")
    ax.quiver(0, 0, 0, 0, 0, 2.2, color=GRAY, arrow_length_ratio=.06)
    theta = np.linspace(-.7, 4.4, 120)
    xr, yr = .35 * np.cos(theta), .35 * np.sin(theta)
    ax.plot(xr, yr, np.full_like(theta, 1.9), color=GREEN, lw=1.7)
    ax.quiver(xr[-1], yr[-1], 1.9, -.15 * np.sin(theta[-1]), .15 * np.cos(theta[-1]), 0,
              color=GREEN, arrow_length_ratio=.5)
    ax.text(.5, .1, 2.0, r"$\omega$")
    ax.text(-1.35, -.9, 1.8, r"$z=\alpha\rho^2$")
    ax.set(xlabel="$x$", ylabel="$y$", zlabel="$z$", zlim=(0, 2.4))
    ax.set_title("Frictionless wire with imposed constant rotation")
    ax.view_init(elev=24, azim=-66)
    save(fig, "rotating-parabolic-wire")


def rotating_effective_potential():
    """B p. 5: Ueff/(m*g*alpha*rho0^2) = (1-ratio^2)*(rho/rho0)^2."""
    fig, ax = plt.subplots(figsize=(8, 5), layout="constrained")
    radius = np.linspace(0, 2, 400)
    for ratio, col, style in [(.6, BLUE, "-"), (1., GRAY, "--"), (1.3, ORANGE, "-")]:
        ax.plot(radius, (1 - ratio**2) * radius**2, style, color=col, lw=2,
                label=rf"$\omega/\omega_{{\mathrm{{crit}}}}={ratio:g}$")
    axes_at_zero(ax, r"$\rho/\rho_0$", r"$U_{\mathrm{eff}}/(mg\alpha\rho_0^2)$")
    ax.set_xlim(0, 2)
    ax.legend(loc="upper left")
    ax.set_title(r"$\omega_{\mathrm{crit}}=\sqrt{2g\alpha}$")
    save(fig, "rotating-effective-potential")


def phase_space_flow():
    """C p. 5: schematic smooth curves, realized by H=p-f(q).

    Then qdot=1, pdot=f'(q), and each trajectory is p=f(q)+constant.
    Leader arrows from the label are not trajectories.
    """
    fig, ax = plt.subplots(figsize=(9, 5.5), layout="constrained")
    q = np.linspace(0, 5, 400)
    base = .5 * np.sin(.8 * q) + .13 * q
    for i in range(6):
        p = base + .5 * i + .55
        ax.plot(q, p, "--", color=GRAY, lw=1.5)
        curve_arrows(ax, q, p, (.23, .53, .83), BLUE)
        ax.plot(q[0], p[0], "o", color=BLUE, ms=6)
        arrow(ax, (-1.1, .1), (q[0] - .03, p[0]), GRAY)
    ax.text(-1.15, -.15, "initial conditions", ha="left")
    axes_at_zero(ax, "$q_k$", "$p_k$")
    ax.set(xlim=(-1.3, 5.2), ylim=(-.35, 4.1), xticks=[], yticks=[])
    ax.set_title("Smooth trajectories through distinct initial states")
    save(fig, "phase-space-flow")


def harmonic_oscillator_phase():
    """C p. 6: exact constant-energy ellipses, parametrized clockwise."""
    fig, ax = plt.subplots(figsize=(8, 5.8), layout="constrained")
    mass, k = 1., .5
    theta = np.linspace(0, 2 * np.pi, 700)
    for energy, col in zip([.35, .8, 1.4], [GREEN, BLUE, ORANGE]):
        q = np.sqrt(2 * energy / k) * np.cos(theta)
        p = -np.sqrt(2 * mass * energy) * np.sin(theta)
        ax.plot(q, p, color=col, lw=2, label=rf"$E={energy:g}$")
        curve_arrows(ax, q, p, (.08, .38, .68), col)
        np.testing.assert_allclose(p**2 / (2 * mass) + k * q**2 / 2, energy)
    a, b = np.sqrt(2 * 1.4 / k), np.sqrt(2 * mass * 1.4)
    ax.plot([a, 0], [0, -b], "o", color=ORANGE)
    ax.annotate(r"$\sqrt{2E/k}$", (a, 0), (a + .12, .35), fontsize=12)
    ax.annotate(r"$-\sqrt{2mE}$", (0, -b), (.2, -b - .35), fontsize=12)
    axes_at_zero(ax, "$q$", "$p$")
    ax.set(xlim=(-2.8, 3.1), ylim=(-2.15, 2.1), aspect="equal")
    ax.legend(loc="upper left", fontsize=9)
    ax.set_title(r"$H=p^2/(2m)+kq^2/2$; clockwise Hamiltonian flow")
    save(fig, "harmonic-oscillator-phase")


def fixed_parabolic_wire():
    """C p. 7: stationary wire, geometric scale a=1."""
    fig, ax = plt.subplots(figsize=(7, 5), layout="constrained")
    x = np.linspace(-2, 2, 400)
    ax.plot(x, x**2 / 2, color=BLUE, lw=3)
    xb = 1.35
    ax.plot(xb, xb**2 / 2, "o", ms=13, color=ORANGE)
    ax.text(xb + .12, xb**2 / 2 + .07, "$m$")
    arrow(ax, (2.05, 1.65), (2.05, 1.05), ORANGE)
    ax.text(2.18, 1.35, "$g$")
    ax.text(-1.85, 1.95, r"$y=x^2/2$")
    axes_at_zero(ax, "$x$", "$y$")
    ax.set(xlim=(-2.3, 2.5), ylim=(-.2, 2.4), aspect="equal")
    ax.set_title("Bead on a fixed parabolic wire")
    save(fig, "fixed-parabolic-wire")


def bead_rhs(z, mass=1., gravity=1.):
    x, p = z
    return np.array([p / (mass * (1 + x*x)),
                     -mass * gravity * x + x * p*p / (mass * (1 + x*x)**2)])


def bead_energy(z, mass=1., gravity=1.):
    z = np.asarray(z)
    x, p = z[..., 0], z[..., 1]
    return p*p / (2 * mass * (1 + x*x)) + mass * gravity * x*x / 2


def rk4(z0, dt, steps):
    states = np.empty((steps + 1, 2))
    states[0] = z0
    for i in range(steps):
        z = states[i]
        k1 = bead_rhs(z)
        k2 = bead_rhs(z + dt * k1 / 2)
        k3 = bead_rhs(z + dt * k2 / 2)
        k4 = bead_rhs(z + dt * k3)
        states[i + 1] = z + dt * (k1 + 2*k2 + 2*k3 + k4) / 6
    return states


def parabolic_bead_phase():
    """C p. 8: physical vector field, exact contour, and verified RK4 orbit."""
    energy, dt, steps = 2., .01, 4000
    states = rk4([2., 0.], dt, steps)
    refined = rk4([2., 0.], dt / 2, 2 * steps)
    drift = float(np.max(np.abs(bead_energy(states) - energy)) / energy)
    disagreement = float(np.max(np.linalg.norm(states - refined[::2], axis=1)))
    # An independent check that the implemented RHS equals (H_p, -H_x).
    z = np.array([.73, 1.21])
    h = 1e-6
    grad = np.array([(bead_energy(z + h * e) - bead_energy(z - h * e)) / (2*h)
                     for e in np.eye(2)])
    np.testing.assert_allclose(bead_rhs(z), [grad[1], -grad[0]], rtol=1e-8, atol=1e-9)
    assert drift < 1e-7, f"Energy drift too large: {drift}"
    assert disagreement < 1e-6, f"Step refinement disagreement: {disagreement}"
    fig, ax = plt.subplots(figsize=(9, 6.5), layout="constrained")
    grid_x = np.linspace(-2.8, 2.8, 31)
    grid_p = np.linspace(-3.3, 3.3, 33)
    xx, pp = np.meshgrid(grid_x, grid_p)
    u, v = bead_rhs([xx, pp])
    speed = np.hypot(u, v)
    ax.quiver(xx, pp, u / np.maximum(speed, 1e-12), v / np.maximum(speed, 1e-12),
              color="#bec7d0", angles="xy", pivot="mid", scale=38, width=.0023)
    # Smooth closed parametrization of the exact energy contour avoids tip gaps.
    theta = np.linspace(0, 2 * np.pi, 1000)
    x = np.sqrt(2 * energy) * np.cos(theta)
    p = -np.sqrt(2 * energy) * np.sin(theta) * np.sqrt(1 + x*x)
    ax.plot(x, p, color=BLUE, lw=2.8, label="exact energy contour")
    curve_arrows(ax, x, p, (.08, .32, .58, .82), BLUE)
    ax.plot(states[:, 0], states[:, 1], "--", color=ORANGE, lw=1.1, label="RK4 trajectory")
    np.testing.assert_allclose(bead_energy(np.column_stack([x, p])), energy, atol=2e-14)
    pmin, pmax = np.sqrt(2 * energy), energy + .5
    for val, lab in [(pmin, r"$p_{\min}^{(+)}$"), (pmax, r"$p_{\max}^{(+)}$")]:
        ax.plot([0, 2.65], [val, val], ":", color=GRAY, lw=1)
        ax.text(2.66, val, lab, va="center", fontsize=10)
    for val, lab in [(-2, r"$x_{\min}$"), (2, r"$x_{\max}$")]:
        ax.plot([val, val], [0, -2.9], ":", color=GRAY, lw=1)
        ax.text(val, -3.13, lab, ha="center")
    ax.plot(0, 0, "o", color="black", ms=6)
    ax.annotate("stable equilibrium", (0, 0), (.9, -1.0), fontsize=10,
                arrowprops=dict(arrowstyle="->", color=GRAY))
    axes_at_zero(ax, "$x$", "$p_x$")
    ax.set(xlim=(-2.9, 3.35), ylim=(-3.35, 3.4))
    ax.legend(loc="upper left", fontsize=9)
    ax.set_title(r"$H=p_x^2/[2(1+x^2)]+x^2/2$,  $E=2$ ($m=g=a=1$)")
    save(fig, "parabolic-bead-phase")
    report = {
        "method": "classical fourth-order Runge-Kutta", "m": 1, "g": 1, "a": 1,
        "initial_x": 2, "initial_p": 0, "energy": energy,
        "dt": dt, "steps": steps, "duration": dt * steps,
        "max_relative_energy_error": drift,
        "max_state_difference_after_halving_dt": disagreement,
        "hamiltonian_gradient_check": "passed", "exact_energy_contour_check": "passed",
    }
    (OUT / "numerical-validation.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


FIGURES = {
    "phase-space-states": phase_space_states,
    "action-variation": action_variation,
    "variational-routes": variational_routes,
    "rotating-parabolic-wire": rotating_parabolic_wire,
    "rotating-effective-potential": rotating_effective_potential,
    "phase-space-flow": phase_space_flow,
    "harmonic-oscillator-phase": harmonic_oscillator_phase,
    "fixed-parabolic-wire": fixed_parabolic_wire,
    "parabolic-bead-phase": parabolic_bead_phase,
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--figure", choices=["all", *FIGURES], default="all")
    args = parser.parse_args()
    selected = FIGURES.values() if args.figure == "all" else [FIGURES[args.figure]]
    for draw in selected:
        draw()


if __name__ == "__main__":
    main()
