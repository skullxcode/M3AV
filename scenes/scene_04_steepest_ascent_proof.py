"""Scene 4: Worked Example — Directional Derivative & Proof of Steepest Increase.

Combines 2D unit-circle rotation, live orthogonal projection onto nabla f, live MathTex angle readout,
and a synchronized live parabolic surface-profile slice g(s) whose tangent tilts in real time.
"""

from __future__ import annotations

import math

import numpy as np
from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Arc,
    Axes,
    Circle,
    Create,
    DashedLine,
    Dot,
    FadeIn,
    FadeOut,
    Indicate,
    Line,
    MathTex,
    NumberPlane,
    RoundedRectangle,
    Scene,
    Text,
    VGroup,
    ValueTracker,
    Write,
    always_redraw,
)

from components.palette import (
    AXIS_COLOR,
    BG_NAVY,
    CONTOUR_CYAN,
    DIRECTION_NEUTRAL,
    GRADIENT_GOLD,
    GRADIENT_GOLD_BRIGHT,
    PANEL_BORDER,
    PANEL_DARK,
    ROUTE_A_COLOR,
    ROUTE_NEG_COLOR,
    SLICE_X_CORAL,
    SLICE_Y_MINT,
    TANGENT_COLOR,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
)
from components.reusable_animations import CueTimeline
from components.typography import clamp_to_frame, make_pill_label, make_scene_header
from components.vector_helpers import make_2d_vector
from config import SAMPLE_POINT, SANS_FONT
from math_core import f, gradient, gradient_magnitude, normalized_gradient, unit_vector_from_angle


class Scene04SteepestAscentProof(Scene):
    def construct(self) -> None:
        self.camera.background_color = BG_NAVY
        timeline = CueTimeline(self, "scene_04")

        header = make_scene_header(
            "Why the Gradient Is Steepest Ascent",
            "Directional derivative, orthogonal projection, and live surface slope",
        )

        plane = NumberPlane(
            x_range=(-0.8, 4.4, 1.0),
            y_range=(-0.8, 5.6, 1.0),
            x_length=4.68,
            y_length=5.76,
            background_line_style={"stroke_color": "#1B2E48", "stroke_width": 1.1},
            axis_config={
                "color": AXIS_COLOR,
                "stroke_width": 2.0,
                "include_tip": True,
                "tip_length": 0.15,
                "include_numbers": True,
                "font_size": 16,
                "decimal_number_config": {"num_decimal_places": 0, "color": AXIS_COLOR},
            },
        )
        plane.move_to([-3.65, -0.45, 0.0])
        x_lbl = MathTex("x", font_size=26, color=TEXT_PRIMARY).next_to(plane.c2p(4.4, 0.0), RIGHT, buff=0.08)
        y_lbl = MathTex("y", font_size=26, color=TEXT_PRIMARY).next_to(plane.c2p(0.0, 5.6), UP, buff=0.08)
        plane_caption = Text("Top-down xy-input plane (1:1 scale)", font=SANS_FONT, font_size=15, color=TEXT_SECONDARY)
        plane_caption.next_to(plane, DOWN, buff=0.12)

        p0 = plane.c2p(*SAMPLE_POINT)
        sample_dot = Dot(p0, radius=0.075, color=GRADIENT_GOLD)
        sample_lbl = make_pill_label(MathTex("P(1,1)", font_size=21, color=GRADIENT_GOLD), pad_x=0.12, pad_y=0.06)
        sample_lbl.next_to(sample_dot, UP * 0.40 + LEFT * 0.45, buff=0.05)

        grad_vec = gradient(*SAMPLE_POINT)  # (2, 4)
        g_hat = normalized_gradient(*SAMPLE_POINT)
        grad_theta = math.atan2(grad_vec[1], grad_vec[0])
        grad_mag = gradient_magnitude(*SAMPLE_POINT)
        grad_arrow = make_2d_vector(plane, SAMPLE_POINT, grad_vec, color=GRADIENT_GOLD, scale=1.0, stroke_width=5.0)
        grad_lbl = MathTex(r"\nabla f(1,1)=(2,4)", font_size=22, color=GRADIENT_GOLD).next_to(
            grad_arrow.get_end(), UP * 0.35 + LEFT * 0.35, buff=0.06
        )

        one_unit_scene = abs(plane.c2p(2.0, 1.0)[0] - plane.c2p(1.0, 1.0)[0])
        unit_circle = Circle(radius=one_unit_scene, color="#3A5B82", stroke_width=1.6, stroke_opacity=0.75).move_to(p0)

        right_x = 3.05

        theta_tracker = ValueTracker(math.radians(20.0))
        u_arrow = always_redraw(
            lambda: make_2d_vector(
                plane,
                SAMPLE_POINT,
                unit_vector_from_angle(theta_tracker.get_value()),
                color=CONTOUR_CYAN,
                scale=1.0,
                stroke_width=4.6,
            )
        )
        u_lbl = always_redraw(
            lambda: make_pill_label(
                MathTex(r"\mathbf{u}", font_size=22, color=CONTOUR_CYAN),
                pad_x=0.08,
                pad_y=0.05,
                bg_opacity=0.88,
            ).move_to(
                plane.c2p(
                    1.0 + 1.18 * math.cos(theta_tracker.get_value()) - 0.30 * math.sin(theta_tracker.get_value()),
                    1.0 + 1.18 * math.sin(theta_tracker.get_value()) + 0.30 * math.cos(theta_tracker.get_value()),
                )
            )
        )

        intro_title = Text("Testing Any Direction from P(1, 1)", font=SANS_FONT, font_size=22, color=GRADIENT_GOLD, weight="BOLD")
        intro_sub = Text("Which compass direction maximizes height increase?", font=SANS_FONT, font_size=18, color=TEXT_PRIMARY)
        intro_grp = VGroup(intro_title, intro_sub).arrange(DOWN, aligned_edge=LEFT, buff=0.10).move_to([right_x, 2.05, 0.0])

        # Cue S4_01
        def beat_s4_01(dur: float) -> None:
            self.play(
                FadeIn(header),
                FadeIn(plane), FadeIn(x_lbl), FadeIn(y_lbl), FadeIn(plane_caption),
                FadeIn(sample_dot), FadeIn(sample_lbl),
                Create(grad_arrow), FadeIn(grad_lbl),
                run_time=max(2.2, dur * 0.42),
            )
            self.play(
                FadeIn(intro_grp), Create(u_arrow), FadeIn(u_lbl),
                theta_tracker.animate.set_value(math.radians(32.0)),
                run_time=max(2.0, dur * 0.38),
            )

        timeline.run_cue("S4_01", beat_s4_01, pre_wait=0.15, post_pause=0.30)

        # Cue S4_02: Unit Vector |u| = 1
        unit_title = Text("Magnitude |v| & Unit Vector u", font=SANS_FONT, font_size=21, color=CONTOUR_CYAN, weight="BOLD")
        unit_sub = Text("Length |u| = 1 isolates pure direction without step bias.", font=SANS_FONT, font_size=17, color=TEXT_SECONDARY)
        unit_eq = MathTex(r"|\mathbf{u}| = 1", font_size=36, color=CONTOUR_CYAN)
        unit_grp = VGroup(unit_title, unit_sub, unit_eq).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to([right_x, 1.85, 0.0])

        def beat_s4_02(dur: float) -> None:
            self.play(
                FadeOut(intro_grp),
                FadeIn(unit_title), FadeIn(unit_sub), Write(unit_eq),
                Create(unit_circle),
                run_time=max(2.4, dur * 0.38),
            )
            self.play(theta_tracker.animate.set_value(math.radians(22.0)), run_time=max(2.0, dur * 0.34))

        timeline.run_cue("S4_02", beat_s4_02, pre_wait=0.0, post_pause=0.30)

        # Cue S4_03: u = (cos theta, sin theta)
        ref_ray = DashedLine(p0, plane.c2p(2.45, 1.0), color=DIRECTION_NEUTRAL, stroke_width=1.8)
        theta_arc = always_redraw(
            lambda: Arc(
                radius=0.38,
                start_angle=0.0,
                angle=max(1e-3, theta_tracker.get_value()),
                arc_center=p0,
                color=DIRECTION_NEUTRAL,
                stroke_width=2.2,
            )
            if abs(theta_tracker.get_value()) > 0.02
            else VGroup()
        )
        theta_lbl = always_redraw(
            lambda: MathTex(r"\theta", font_size=20, color=DIRECTION_NEUTRAL).move_to(
                p0 + np.array([0.52 * math.cos(theta_tracker.get_value() / 2.0), 0.52 * math.sin(theta_tracker.get_value() / 2.0), 0.0])
            )
            if abs(theta_tracker.get_value()) > 0.08
            else VGroup()
        )
        cos_proj = always_redraw(
            lambda: DashedLine(
                p0,
                plane.c2p(1.0 + math.cos(theta_tracker.get_value()), 1.0),
                color=SLICE_X_CORAL,
                stroke_width=2.4,
            )
        )
        sin_proj = always_redraw(
            lambda: DashedLine(
                plane.c2p(1.0 + math.cos(theta_tracker.get_value()), 1.0),
                plane.c2p(1.0 + math.cos(theta_tracker.get_value()), 1.0 + math.sin(theta_tracker.get_value())),
                color=SLICE_Y_MINT,
                stroke_width=2.4,
            )
        )
        u_trig_eq = MathTex(r"\mathbf{u} = (\cos\theta,\; \sin\theta)", font_size=34, color=CONTOUR_CYAN).move_to([right_x, 0.20, 0.0])
        trig_note = Text(
            "cos θ = x-component,   sin θ = y-component",
            font=SANS_FONT,
            font_size=17,
            color=TEXT_SECONDARY,
        ).next_to(u_trig_eq, DOWN, buff=0.14)

        def beat_s4_03(dur: float) -> None:
            self.play(
                Create(ref_ray), Create(theta_arc), FadeIn(theta_lbl),
                Create(cos_proj), Create(sin_proj),
                run_time=max(1.8, dur * 0.28),
            )
            self.play(
                theta_tracker.animate.set_value(math.radians(40.0)),
                Write(u_trig_eq), FadeIn(trig_note),
                run_time=max(2.4, dur * 0.38),
            )
            self.play(theta_tracker.animate.set_value(math.radians(22.0)), run_time=max(1.5, dur * 0.22))

        timeline.run_cue("S4_03", beat_s4_03, pre_wait=0.0, post_pause=0.35)

        # Cue S4_04: Directional derivative definition
        step_dot = Dot(plane.c2p(1.0 + 0.35 * math.cos(math.radians(22)), 1.0 + 0.35 * math.sin(math.radians(22))), radius=0.055, color=GRADIENT_GOLD)
        dir_title = Text("Directional Derivative", font=SANS_FONT, font_size=22, color=CONTOUR_CYAN, weight="BOLD")
        dir_sub = Text("Instantaneous rate of height change along unit vector u", font=SANS_FONT, font_size=17, color=TEXT_SECONDARY)
        dir_eq = MathTex(r"D_{\mathbf{u}} f = \nabla f \cdot \mathbf{u}", font_size=40, color=TEXT_PRIMARY)
        dir_grp = VGroup(dir_title, dir_sub, dir_eq).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to([right_x, 1.85, 0.0])

        def beat_s4_04(dur: float) -> None:
            self.play(
                FadeOut(unit_grp), FadeOut(u_trig_eq), FadeOut(trig_note),
                FadeIn(dir_title), FadeIn(dir_sub), Write(dir_eq),
                FadeIn(step_dot, scale=1.4),
                run_time=max(2.6, dur * 0.45),
            )
            self.play(
                step_dot.animate.move_to(plane.c2p(1.0 + 0.8 * math.cos(math.radians(22)), 1.0 + 0.8 * math.sin(math.radians(22)))),
                run_time=max(1.8, dur * 0.30),
            )
            self.play(FadeOut(step_dot), run_time=min(0.6, dur * 0.12))

        timeline.run_cue("S4_04", beat_s4_04, pre_wait=0.0, post_pause=0.30)

        # Cue S4_05: Local tangent-plane linearization + algebraic dot product
        lin_eq1 = MathTex(r"\text{Tangent plane: }\; dz \approx f_x\,dx + f_y\,dy", font_size=26, color=CONTOUR_CYAN)
        lin_eq2 = MathTex(r"\frac{dz}{ds} = f_x\cos\theta + f_y\sin\theta", font_size=28, color=TEXT_PRIMARY)
        lin_grp = VGroup(lin_eq1, lin_eq2).arrange(DOWN, aligned_edge=LEFT, buff=0.10).move_to([right_x, 0.72, 0.0])

        dot_alg_title = Text("Dot Product (component form):", font=SANS_FONT, font_size=19, color=GRADIENT_GOLD, weight="BOLD")
        dot_alg_eq = MathTex(r"(a_1, a_2)\cdot(b_1, b_2) = a_1 b_1 + a_2 b_2", font_size=30, color=TEXT_PRIMARY)
        dot_alg_note = Text("Multiply matching components and add into one scalar", font=SANS_FONT, font_size=16, color=TEXT_SECONDARY)
        dot_alg_grp = VGroup(dot_alg_title, dot_alg_eq, dot_alg_note).arrange(DOWN, aligned_edge=LEFT, buff=0.10).move_to([right_x, -0.78, 0.0])

        zoom_ring = Circle(radius=one_unit_scene * 0.42, color=CONTOUR_CYAN, stroke_width=2.0).move_to(p0)

        def beat_s4_05(dur: float) -> None:
            self.play(
                FadeIn(zoom_ring, scale=1.5),
                Write(lin_eq1),
                Indicate(cos_proj, color=SLICE_X_CORAL, scale_factor=1.15),
                Indicate(sin_proj, color=SLICE_Y_MINT, scale_factor=1.15),
                run_time=max(2.6, dur * 0.36),
            )
            self.play(
                FadeOut(zoom_ring),
                Write(lin_eq2),
                run_time=max(2.0, dur * 0.24),
            )
            self.play(
                FadeIn(dot_alg_title),
                Write(dot_alg_eq),
                FadeIn(dot_alg_note),
                Indicate(lin_eq2, color=GRADIENT_GOLD_BRIGHT, scale_factor=1.05),
                run_time=max(2.6, dur * 0.32),
            )

        timeline.run_cue("S4_05", beat_s4_05, pre_wait=0.0, post_pause=0.30)

        # Cue S4_06: Numerical dot product example East (2,4).(1,0) = 2
        dot_ex_eq = MathTex(r"\text{East: }(2,4)\cdot(1,0) = 2(1) + 4(0) = 2", font_size=30, color=ROUTE_A_COLOR).move_to([right_x, -2.15, 0.0])

        def beat_s4_06(dur: float) -> None:
            self.play(theta_tracker.animate.set_value(0.0), run_time=max(1.6, dur * 0.32))
            self.play(Write(dot_ex_eq), run_time=max(2.2, dur * 0.42))

        timeline.run_cue("S4_06", beat_s4_06, pre_wait=0.0, post_pause=0.35)

        # Cue S4_07: Geometric dot product + LIVE ORTHOGONAL PROJECTION onto grad ray!
        grad_ray = DashedLine(
            plane.c2p(1.0 - 1.15 * g_hat[0], 1.0 - 1.15 * g_hat[1]),
            plane.c2p(1.0 + 2.20 * g_hat[0], 1.0 + 2.20 * g_hat[1]),
            color="#6E5D2F",
            stroke_width=1.8,
        )

        def _proj_pt():
            c_phi = math.cos(theta_tracker.get_value() - grad_theta)
            return plane.c2p(1.0 + c_phi * g_hat[0], 1.0 + c_phi * g_hat[1])

        def _u_tip():
            th = theta_tracker.get_value()
            return plane.c2p(1.0 + math.cos(th), 1.0 + math.sin(th))

        proj_drop = always_redraw(
            lambda: DashedLine(_u_tip(), _proj_pt(), color=GRADIENT_GOLD_BRIGHT, stroke_width=2.0)
            if abs(math.sin(theta_tracker.get_value() - grad_theta)) > 0.04
            else VGroup()
        )
        proj_bar = always_redraw(
            lambda: Line(
                p0,
                _proj_pt(),
                color=GRADIENT_GOLD_BRIGHT if math.cos(theta_tracker.get_value() - grad_theta) >= 0 else ROUTE_NEG_COLOR,
                stroke_width=7.0,
            )
            if abs(math.cos(theta_tracker.get_value() - grad_theta)) > 0.04
            else VGroup()
        )

        phi_arc = always_redraw(
            lambda: Arc(
                radius=0.52,
                start_angle=min(grad_theta, theta_tracker.get_value()),
                angle=max(1e-3, abs(theta_tracker.get_value() - grad_theta)),
                arc_center=p0,
                color=GRADIENT_GOLD_BRIGHT,
                stroke_width=2.6,
            )
            if abs(theta_tracker.get_value() - grad_theta) > 0.04
            else VGroup()
        )
        phi_lbl = always_redraw(
            lambda: MathTex(r"\phi", font_size=22, color=GRADIENT_GOLD_BRIGHT).move_to(
                p0 + np.array(
                    [
                        0.72 * math.cos(0.5 * (grad_theta + theta_tracker.get_value())),
                        0.72 * math.sin(0.5 * (grad_theta + theta_tracker.get_value())),
                        0.0,
                    ]
                )
            )
            if abs(theta_tracker.get_value() - grad_theta) > 0.14
            else VGroup()
        )

        dot_geom_eq = MathTex(r"\mathbf{a}\cdot\mathbf{b} = |\mathbf{a}|\,|\mathbf{b}|\cos\phi", font_size=35, color=TEXT_PRIMARY)
        phi_note = Text("φ = smaller angle;   highlight shows |u| cos φ along ∇f", font=SANS_FONT, font_size=15, color=TEXT_SECONDARY)
        dot_geom_grp = VGroup(dot_geom_eq, phi_note).arrange(DOWN, aligned_edge=LEFT, buff=0.10).move_to([right_x, 0.55, 0.0])

        def beat_s4_07(dur: float) -> None:
            self.add(grad_ray, proj_bar, proj_drop, phi_arc, phi_lbl)
            self.play(
                FadeOut(ref_ray), FadeOut(theta_arc), FadeOut(theta_lbl), FadeOut(cos_proj), FadeOut(sin_proj),
                FadeOut(lin_grp), FadeOut(dot_alg_grp), FadeOut(dot_ex_eq),
                FadeIn(grad_ray),
                theta_tracker.animate.set_value(math.radians(22.0)),
                Write(dot_geom_eq), FadeIn(phi_note),
                run_time=max(2.6, dur * 0.52),
            )

        timeline.run_cue("S4_07", beat_s4_07, pre_wait=0.0, post_pause=0.35)

        # Cue S4_08: Simplify D_u f = |nabla f| cos(phi)
        simp_eq = MathTex(r"D_{\mathbf{u}} f = |\nabla f|\,\underbrace{|\mathbf{u}|}_{=1}\cos\phi", font_size=33, color=TEXT_PRIMARY).move_to([right_x, -0.55, 0.0])
        final_cos_eq = MathTex(r"D_{\mathbf{u}} f = |\nabla f|\cos\phi", font_size=38, color=GRADIENT_GOLD).move_to([right_x, -1.75, 0.0])

        def beat_s4_08(dur: float) -> None:
            self.play(Write(simp_eq), run_time=max(2.0, dur * 0.36))
            self.play(Write(final_cos_eq), run_time=max(1.8, dur * 0.34))
            self.play(Indicate(final_cos_eq, color=GRADIENT_GOLD_BRIGHT, scale_factor=1.06), run_time=min(0.8, dur * 0.14))

        timeline.run_cue("S4_08", beat_s4_08, pre_wait=0.0, post_pause=0.40)

        # Cue S4_09: Live MathTex readout + LIVE PARABOLIC SURFACE PROFILE g(s) along direction u!
        def build_live_readout() -> VGroup:
            theta_val = theta_tracker.get_value()
            phi_rad = (theta_val - grad_theta + math.pi) % (2.0 * math.pi) - math.pi
            phi_deg = abs(math.degrees(phi_rad))
            cos_val = math.cos(phi_rad)
            du_val = grad_mag * cos_val
            l1 = MathTex(rf"\phi \approx {phi_deg:5.1f}^\circ", font_size=26, color=GRADIENT_GOLD_BRIGHT)
            l2 = MathTex(rf"\cos\phi \approx {cos_val:+.3f}", font_size=26, color=CONTOUR_CYAN)
            l3 = MathTex(rf"D_{{\mathbf{{u}}}} f \approx {du_val:+.3f}", font_size=28, color=GRADIENT_GOLD)
            col = VGroup(l1, l2, l3).arrange(DOWN, aligned_edge=LEFT, buff=0.09)
            box = RoundedRectangle(
                corner_radius=0.12,
                width=4.8,
                height=col.height + 0.28,
                fill_color=PANEL_DARK,
                fill_opacity=0.92,
                stroke_color=PANEL_BORDER,
                stroke_width=1.4,
            )
            col.move_to(box.get_center())
            return VGroup(box, col).move_to([right_x, 0.80, 0.0])

        live_panel = always_redraw(build_live_readout)
        cos_bound_note = MathTex(r"-1 \le \cos\phi \le 1", font_size=30, color=CONTOUR_CYAN).move_to([right_x, 1.88, 0.0])

        # Live parabolic slice g(s) = f(1 + s cos th, 1 + s sin th), s in [-0.6, 0.6], z in [0, 7.2]
        slice_box = RoundedRectangle(
            corner_radius=0.12,
            width=4.8,
            height=2.30,
            fill_color=PANEL_DARK,
            fill_opacity=0.92,
            stroke_color=CONTOUR_CYAN,
            stroke_width=1.4,
        ).move_to([right_x, -1.55, 0.0])
        slice_title = VGroup(
            Text("Surface Profile ", font=SANS_FONT, font_size=14, color=CONTOUR_CYAN, weight="BOLD"),
            MathTex(r"g(s)", font_size=19, color=CONTOUR_CYAN),
            Text(" along ", font=SANS_FONT, font_size=14, color=CONTOUR_CYAN, weight="BOLD"),
            MathTex(r"\mathbf{u}", font_size=19, color=CONTOUR_CYAN),
            Text(" (slope = ", font=SANS_FONT, font_size=14, color=TEXT_SECONDARY),
            MathTex(r"D_{\mathbf{u}} f", font_size=19, color=GRADIENT_GOLD),
            Text(")", font=SANS_FONT, font_size=14, color=TEXT_SECONDARY),
        ).arrange(RIGHT, buff=0.05)
        if slice_title.width > slice_box.width - 0.36:
            slice_title.scale_to_fit_width(slice_box.width - 0.36)
        slice_title.next_to(slice_box.get_top(), DOWN, buff=0.11)
        slice_axes = Axes(
            x_range=(-0.75, 0.75, 0.5),
            y_range=(0.0, 9.0, 2.0),
            x_length=3.7,
            y_length=1.42,
            axis_config={
                "color": AXIS_COLOR,
                "stroke_width": 1.6,
                "include_tip": True,
                "tip_length": 0.10,
                "tick_size": 0.04,
                "include_numbers": False,
            },
        ).move_to([right_x - 0.06, -1.70, 0.0])
        for ax in (slice_axes.x_axis, slice_axes.y_axis):
            ax.get_tip().scale(0.42)
        slice_pt_dot = Dot(slice_axes.c2p(0.0, 3.0), radius=0.055, color=GRADIENT_GOLD)
        slice_z3_tick = Line(slice_axes.c2p(-0.04, 3.0), slice_axes.c2p(0.04, 3.0), color=GRADIENT_GOLD, stroke_width=1.8)
        slice_axes_labels = VGroup(
            MathTex("s", font_size=15, color=TEXT_SECONDARY).next_to(slice_axes.c2p(0.75, 0.0), RIGHT, buff=0.06),
            MathTex("z", font_size=15, color=TEXT_SECONDARY).next_to(slice_axes.c2p(0.0, 9.0), RIGHT, buff=0.08),
            MathTex("2", font_size=11, color=AXIS_COLOR).next_to(slice_axes.c2p(0.0, 2.0), LEFT, buff=0.09),
            MathTex("3", font_size=11, color=GRADIENT_GOLD).next_to(slice_axes.c2p(0.0, 3.0), LEFT, buff=0.23),
            MathTex("4", font_size=11, color=AXIS_COLOR).next_to(slice_axes.c2p(0.0, 4.0), LEFT, buff=0.09),
            MathTex("6", font_size=11, color=AXIS_COLOR).next_to(slice_axes.c2p(0.0, 6.0), LEFT, buff=0.09),
            MathTex("-0.5", font_size=12, color=AXIS_COLOR).next_to(slice_axes.c2p(-0.5, 0.0), DOWN, buff=0.10),
            MathTex("+0.5", font_size=12, color=AXIS_COLOR).next_to(slice_axes.c2p(0.5, 0.0), DOWN, buff=0.10),
        )

        def _build_slice_curve_and_tangent():
            th = theta_tracker.get_value()
            ux, uy = math.cos(th), math.sin(th)
            curve = slice_axes.plot(
                lambda s: f(1.0 + s * ux, 1.0 + s * uy),
                x_range=[-0.6, 0.6, 0.05],
                color=CONTOUR_CYAN,
                stroke_width=3.2,
            )
            slope = grad_vec[0] * ux + grad_vec[1] * uy
            ds = 0.36
            t_col = GRADIENT_GOLD if slope > 0.2 else (ROUTE_NEG_COLOR if slope < -0.2 else TANGENT_COLOR)
            tan = Line(
                slice_axes.c2p(-ds, 3.0 - ds * slope),
                slice_axes.c2p(ds, 3.0 + ds * slope),
                color=t_col,
                stroke_width=4.0,
            )
            return VGroup(curve, tan)

        live_slice = always_redraw(_build_slice_curve_and_tangent)

        def _build_status_badge() -> Text:
            th = theta_tracker.get_value()
            phi_deg = abs(math.degrees((th - grad_theta + math.pi) % (2.0 * math.pi) - math.pi))
            if phi_deg < 4.0:
                t = Text("φ = 0°  →  cos(0°) = +1  →  MAXIMUM ASCENT", font=SANS_FONT, font_size=17, color=GRADIENT_GOLD, weight="BOLD")
            elif abs(phi_deg - 90.0) < 4.0:
                t = Text("φ = 90°  →  cos(90°) = 0  →  FLAT (ZERO RATE)", font=SANS_FONT, font_size=17, color=TANGENT_COLOR, weight="BOLD")
            elif phi_deg > 176.0:
                t = Text("φ = 180°  →  cos(180°) = -1  →  STEEPEST DESCENT", font=SANS_FONT, font_size=17, color=ROUTE_NEG_COLOR, weight="BOLD")
            else:
                t = Text("Rotating u shifts projection & tilts surface tangent", font=SANS_FONT, font_size=16, color=TEXT_SECONDARY)
            return t.move_to([right_x, -3.10, 0.0])

        status_badge = always_redraw(_build_status_badge)

        def beat_s4_09(dur: float) -> None:
            self.play(
                FadeOut(dir_grp), FadeOut(dot_geom_grp), FadeOut(simp_eq),
                final_cos_eq.animate.scale(0.95).move_to([right_x, 2.45, 0.0]),
                Write(cos_bound_note),
                FadeIn(live_panel),
                FadeIn(slice_box), FadeIn(slice_title), FadeIn(slice_axes), FadeIn(slice_axes_labels), FadeIn(live_slice), FadeIn(slice_pt_dot), FadeIn(slice_z3_tick),
                FadeIn(status_badge),
                run_time=max(1.6, dur * 0.30),
            )
            self.play(theta_tracker.animate.set_value(grad_theta - math.radians(32.0)), run_time=max(3.2, dur * 0.56))

        timeline.run_cue("S4_09", beat_s4_09, pre_wait=0.0, post_pause=0.30)

        # Cue S4_10: Rotate cleanly to phi = 0° (steepest ascent, tangent pitched maximally up)
        def beat_s4_10(dur: float) -> None:
            self.play(theta_tracker.animate.set_value(grad_theta), run_time=max(3.4, dur * 0.55))
            self.play(Indicate(grad_arrow, color=GRADIENT_GOLD_BRIGHT, scale_factor=1.06), run_time=min(0.8, dur * 0.14))

        timeline.run_cue("S4_10", beat_s4_10, pre_wait=0.0, post_pause=0.45)

        # Cue S4_11: Smooth sweep to phi = 90° (flat horizontal tangent) then phi = 180° (steep plunge)
        def beat_s4_11(dur: float) -> None:
            self.play(theta_tracker.animate.set_value(grad_theta - math.pi / 2.0), run_time=max(3.2, dur * 0.36))
            self.wait(min(1.1, dur * 0.14))
            self.play(theta_tracker.animate.set_value(grad_theta - math.pi), run_time=max(3.2, dur * 0.36))

        timeline.run_cue("S4_11", beat_s4_11, pre_wait=0.0, post_pause=0.45)

        # Cue S4_12: Fade ALL right-column live visuals cleanly out FIRST, then present boxed theorem
        box_eq1 = MathTex(r"\max_{|\mathbf{u}|=1} D_{\mathbf{u}} f = |\nabla f|", font_size=36, color=GRADIENT_GOLD)
        box_eq2 = MathTex(r"\mathbf{u}_{\max} = \frac{\nabla f}{|\nabla f|}", font_size=38, color=CONTOUR_CYAN)
        norm_note = Text(
            "Normalize: divide nonzero ∇f by |∇f|\n(keeps direction, makes length = 1)",
            font=SANS_FONT,
            font_size=17,
            color=TEXT_PRIMARY,
            line_spacing=1.18,
        )
        thm_content = VGroup(box_eq1, box_eq2, norm_note).arrange(DOWN, buff=0.22)
        thm_box = RoundedRectangle(
            corner_radius=0.16,
            width=max(thm_content.width + 0.60, 5.4),
            height=thm_content.height + 0.50,
            fill_color=PANEL_DARK,
            fill_opacity=0.94,
            stroke_color=GRADIENT_GOLD,
            stroke_width=2.0,
        )
        thm_content.move_to(thm_box.get_center())
        thm_panel = VGroup(thm_box, thm_content).move_to([right_x, -0.45, 0.0])
        clamp_to_frame(thm_panel)

        def beat_s4_12(dur: float) -> None:
            self.play(
                FadeOut(live_panel), FadeOut(cos_bound_note), FadeOut(final_cos_eq),
                FadeOut(slice_box), FadeOut(slice_title), FadeOut(slice_axes), FadeOut(slice_axes_labels), FadeOut(live_slice), FadeOut(slice_pt_dot), FadeOut(slice_z3_tick),
                FadeOut(status_badge),
                theta_tracker.animate.set_value(grad_theta),
                run_time=max(1.4, dur * 0.22),
            )
            self.play(FadeIn(thm_box), Write(box_eq1), run_time=max(1.8, dur * 0.25))
            self.play(Write(box_eq2), FadeIn(norm_note), run_time=max(1.8, dur * 0.25))
            self.play(Indicate(box_eq2, color=CONTOUR_CYAN, scale_factor=1.06), run_time=min(0.7, dur * 0.10))

        timeline.run_cue("S4_12", beat_s4_12, pre_wait=0.0, post_pause=0.40)
        for m in (u_arrow, u_lbl, proj_bar, proj_drop, phi_arc, phi_lbl):
            m.clear_updaters()
        self.play(
            FadeOut(header), FadeOut(thm_panel), FadeOut(plane_caption),
            FadeOut(grad_lbl), FadeOut(grad_ray), FadeOut(proj_bar), FadeOut(proj_drop),
            FadeOut(phi_arc), FadeOut(phi_lbl), FadeOut(unit_circle),
            FadeOut(u_arrow), FadeOut(u_lbl),
            run_time=0.45,
        )
        self.wait(0.10)
        timeline.save()
