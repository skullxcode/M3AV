"""Scene 1: Hook / Context.

Motivate the central steepest-ascent question geometrically before introducing formal formulas.
"""

from __future__ import annotations

from manim import (
    DEGREES,
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Create,
    DashedVMobject,
    FadeIn,
    FadeOut,
    ParametricFunction,
    Rectangle,
    RoundedRectangle,
    Text,
    ThreeDScene,
    VGroup,
    Write,
    smooth,
)

from components.axes_helpers import build_3d_axis_numbers, create_3d_axes
from components.palette import (
    BG_NAVY,
    GRADIENT_GOLD,
    PANEL_DARK,
    ROUTE_A_COLOR,
    ROUTE_B_COLOR,
    ROUTE_C_COLOR,
    SLICE_X_CORAL,
    SLICE_Y_MINT,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
)
from components.reusable_animations import CueTimeline
from components.surface_helpers import (
    build_base_grid_3d,
    build_lifted_path_3d,
    build_paraboloid_surface,
    make_surface_point_marker,
)
from components.typography import clamp_to_frame
from config import SAMPLE_POINT, SANS_FONT
from math_core import f, normalized_gradient


class Scene01Hook(ThreeDScene):
    def construct(self) -> None:
        self.camera.background_color = BG_NAVY
        timeline = CueTimeline(self, "scene_01")

        # Keep full [-1.75, 1.75] bowl completely inside frame; theta=-32° cleanly separates A, B, C
        self.set_camera_orientation(phi=62 * DEGREES, theta=-60 * DEGREES, zoom=0.88)
        axes, _ = create_3d_axes(
            x_range=(-2.0, 2.0, 1.0),
            y_range=(-2.0, 2.0, 1.0),
            z_range=(0.0, 10.0, 2.0),
            x_length=5.0,
            y_length=5.0,
            z_length=3.3,
        )
        grid_3d = build_base_grid_3d(axes, bound=1.75)
        xy_nums, _ = build_3d_axis_numbers(axes, xy_vals=(-1, 1, 2))
        stage = VGroup(axes, grid_3d, *xy_nums).shift([0.0, 0.0, -1.35])
        surface = build_paraboloid_surface(axes, resolution=(26, 26), fill_opacity=0.78)

        # Floor projection lines for P(1, 1) on z = 0
        proj_x = DashedVMobject(
            ParametricFunction(lambda t: axes.c2p(1.0, t, 0.0), t_range=[0.0, 1.0, 0.05], color=SLICE_X_CORAL, stroke_width=2.0),
            num_dashes=6,
        )
        proj_y = DashedVMobject(
            ParametricFunction(lambda t: axes.c2p(t, 1.0, 0.0), t_range=[0.0, 1.0, 0.05], color=SLICE_Y_MINT, stroke_width=2.0),
            num_dashes=6,
        )

        dot_2d, stem, dot_3d = make_surface_point_marker(axes, *SAMPLE_POINT)
        you_badge_text = Text("YOU ARE HERE", font=SANS_FONT, font_size=20, color=GRADIENT_GOLD, weight="BOLD")
        you_coord_text = Text("Input (1, 1)  |  Height 3", font=SANS_FONT, font_size=16, color=TEXT_PRIMARY)
        you_content = VGroup(you_badge_text, you_coord_text).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
        you_box = RoundedRectangle(
            corner_radius=0.10,
            width=you_content.width + 0.34,
            height=you_content.height + 0.24,
            fill_color=PANEL_DARK,
            fill_opacity=0.88,
            stroke_color=GRADIENT_GOLD,
            stroke_width=1.5,
        )
        you_content.move_to(you_box.get_center())
        you_badge = VGroup(you_box, you_content).to_corner(UP + RIGHT, buff=0.45)

        # Cue S1_01: faint grid + coordinate ticks emerge, bowl grows across full cue while camera orbits
        def beat_s1_01(dur: float) -> None:
            self.begin_ambient_camera_rotation(rate=0.065)
            self.add_fixed_orientation_mobjects(*xy_nums)
            self.play(FadeIn(grid_3d), *[FadeIn(n) for n in xy_nums], run_time=min(2.0, dur * 0.32))
            self.play(Create(surface, run_time=max(2.6, dur * 0.62), rate_func=smooth))

        timeline.run_cue("S1_01", beat_s1_01, pre_wait=0.7, post_pause=0.35)

        # Cue S1_02: settle smoothly to theta=-32° while marking (1, 1) and rising height to (1, 1, 3)
        def beat_s1_02(dur: float) -> None:
            self.stop_ambient_camera_rotation()
            self.move_camera(phi=62 * DEGREES, theta=-32 * DEGREES, run_time=min(2.1, dur * 0.42))
            self.play(
                Create(proj_x), Create(proj_y), FadeIn(dot_2d),
                run_time=min(1.2, dur * 0.22),
            )
            self.add_fixed_in_frame_mobjects(you_badge)
            self.play(
                Create(stem), FadeIn(dot_3d, scale=1.4), FadeIn(you_badge),
                run_time=min(1.6, dur * 0.32),
            )

        timeline.run_cue("S1_02", beat_s1_02, pre_wait=0.0, post_pause=0.35)

        # Cue S1_03: three equal-step routes A (East), B (North), C (Steepest) with computed height gain
        step_len = 0.62
        u_east = (1.0, 0.0)
        u_north = (0.0, 1.0)
        u_best = normalized_gradient(*SAMPLE_POINT)
        z0 = f(*SAMPLE_POINT)
        dz_a = f(1.0 + step_len * u_east[0], 1.0 + step_len * u_east[1]) - z0
        dz_b = f(1.0 + step_len * u_north[0], 1.0 + step_len * u_north[1]) - z0
        dz_c = f(1.0 + step_len * u_best[0], 1.0 + step_len * u_best[1]) - z0

        p_a, l_a, d_a = build_lifted_path_3d(axes, SAMPLE_POINT, u_east, step_len=step_len, color=ROUTE_A_COLOR)
        p_b, l_b, d_b = build_lifted_path_3d(axes, SAMPLE_POINT, u_north, step_len=step_len, color=ROUTE_B_COLOR)
        p_c, l_c, d_c = build_lifted_path_3d(axes, SAMPLE_POINT, u_best, step_len=step_len, color=ROUTE_C_COLOR)

        lbl_a = Text("A", font=SANS_FONT, font_size=22, color=ROUTE_A_COLOR, weight="BOLD").move_to(
            axes.c2p(1.0 + step_len + 0.20, 1.0, f(1.0 + step_len, 1.0) + 0.32)
        )
        lbl_b = Text("B", font=SANS_FONT, font_size=22, color=ROUTE_B_COLOR, weight="BOLD").move_to(
            axes.c2p(1.0 - 0.22, 1.0 + step_len + 0.20, f(1.0, 1.0 + step_len) + 0.42)
        )
        lbl_c = Text("C", font=SANS_FONT, font_size=22, color=ROUTE_C_COLOR, weight="BOLD").move_to(
            axes.c2p(
                1.0 + step_len * u_best[0] + 0.16,
                1.0 + step_len * u_best[1] + 0.16,
                f(1.0 + step_len * u_best[0], 1.0 + step_len * u_best[1]) + 0.42,
            )
        )

        row_a = Text(f"A: East (+x)  →  +{dz_a:.2f} height", font=SANS_FONT, font_size=18, color=ROUTE_A_COLOR)
        row_b = Text(f"B: North (+y)  →  +{dz_b:.2f} height", font=SANS_FONT, font_size=18, color=ROUTE_B_COLOR)
        row_c = Text(f"C: Angled steepest  →  +{dz_c:.2f} (MAX)", font=SANS_FONT, font_size=18, color=ROUTE_C_COLOR, weight="BOLD")
        legend_rows = VGroup(
            row_a,
            row_b,
            row_c,
            Text("Equal step size 0.62 in xy-plane", font=SANS_FONT, font_size=15, color=TEXT_SECONDARY),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.10)
        legend_box = RoundedRectangle(
            corner_radius=0.12,
            width=legend_rows.width + 0.38,
            height=legend_rows.height + 0.28,
            fill_color=PANEL_DARK,
            fill_opacity=0.90,
            stroke_color="#2A4468",
            stroke_width=1.4,
        )
        legend_rows.move_to(legend_box.get_center())
        route_legend = VGroup(legend_box, legend_rows).to_corner(UP + LEFT, buff=0.45)

        def beat_s1_03(dur: float) -> None:
            self.add_fixed_in_frame_mobjects(route_legend)
            self.add_fixed_orientation_mobjects(lbl_a, lbl_b, lbl_c)
            lbl_a.set_opacity(0)
            lbl_b.set_opacity(0)
            lbl_c.set_opacity(0)
            row_a.set_opacity(0.25)
            row_b.set_opacity(0.25)
            row_c.set_opacity(0.25)
            t_each = max(1.8, dur * 0.30)
            self.play(
                FadeIn(legend_box), FadeIn(legend_rows[3]),
                row_a.animate.set_opacity(1), Create(p_a), Create(l_a), FadeIn(d_a), lbl_a.animate.set_opacity(1),
                run_time=t_each,
            )
            self.play(
                row_b.animate.set_opacity(1), Create(p_b), Create(l_b), FadeIn(d_b), lbl_b.animate.set_opacity(1),
                run_time=t_each,
            )
            self.play(
                row_c.animate.set_opacity(1), Create(p_c), Create(l_c), FadeIn(d_c), lbl_c.animate.set_opacity(1),
                run_time=t_each,
            )

        timeline.run_cue("S1_03", beat_s1_03, pre_wait=0.0, post_pause=0.55)

        # Cue S1_04: fade HUD clutter cleanly as scene dims behind central question
        dim_overlay = Rectangle(width=15.0, height=9.0, fill_color=BG_NAVY, fill_opacity=0.68, stroke_width=0)
        question_line1 = Text("Which direction makes you climb", font=SANS_FONT, font_size=38, color=TEXT_PRIMARY, weight="BOLD")
        question_line2 = Text("as quickly as possible?", font=SANS_FONT, font_size=38, color=TEXT_PRIMARY, weight="BOLD")
        question_group = VGroup(question_line1, question_line2).arrange(DOWN, buff=0.16)
        answer_badge = Text(
            "Answer in multivariable calculus:  The Gradient",
            font=SANS_FONT,
            font_size=26,
            color=GRADIENT_GOLD,
            weight="BOLD",
        )
        answer_badge.next_to(question_group, DOWN, buff=0.42)
        prompt_card = VGroup(question_group, answer_badge)
        prompt_box = RoundedRectangle(
            corner_radius=0.18,
            width=prompt_card.width + 0.8,
            height=prompt_card.height + 0.65,
            fill_color=PANEL_DARK,
            fill_opacity=0.94,
            stroke_color=GRADIENT_GOLD,
            stroke_width=1.8,
        )
        prompt_card.move_to(prompt_box.get_center())
        full_prompt = VGroup(prompt_box, question_group, answer_badge)
        clamp_to_frame(full_prompt)

        def beat_s1_04(dur: float) -> None:
            self.add_fixed_in_frame_mobjects(dim_overlay, prompt_box, question_group)
            self.play(
                FadeOut(route_legend),
                FadeOut(you_badge),
                FadeIn(dim_overlay),
                FadeIn(prompt_box),
                run_time=min(0.85, dur * 0.14),
            )
            self.play(Write(question_group, run_time=max(2.2, dur * 0.38)))
            self.wait(min(0.9, dur * 0.14))
            self.add_fixed_in_frame_mobjects(answer_badge)
            self.play(FadeIn(answer_badge, shift=UP * 0.12), run_time=max(1.4, dur * 0.24))

        timeline.run_cue("S1_04", beat_s1_04, pre_wait=0.0, post_pause=0.65)
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=0.45)
        timeline.save()
