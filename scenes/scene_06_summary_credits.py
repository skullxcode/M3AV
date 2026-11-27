"""Scene 6: Summary & Credits.

Shows the 3D surface with crisp gradient vector field and contour map side by side,
animates active takeaway highlights across continuous camera drift, and fades cleanly into project credits.
"""

from __future__ import annotations

from manim import (
    DEGREES,
    DOWN,
    LEFT,
    RIGHT,
    Arrow,
    FadeIn,
    FadeOut,
    Indicate,
    MathTex,
    NumberPlane,
    RoundedRectangle,
    Text,
    ThreeDScene,
    VGroup,
)

from components.axes_helpers import build_3d_axis_numbers, create_3d_axes
from components.palette import (
    AXIS_COLOR,
    BG_NAVY,
    CONTOUR_CYAN,
    GRADIENT_GOLD,
    GRADIENT_GOLD_BRIGHT,
    PANEL_BORDER,
    PANEL_DARK,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
)
from components.reusable_animations import CueTimeline
from components.surface_helpers import (
    build_base_grid_3d,
    build_contour_family_2d,
    build_paraboloid_surface,
)
from components.typography import clamp_to_frame, make_scene_header
from components.vector_helpers import make_gradient_field_2d
from config import CONTOUR_LEVELS, DEFAULT_CREDITS, SANS_FONT
from math_core import gradient


class Scene06SummaryCredits(ThreeDScene):
    def construct(self) -> None:
        self.camera.background_color = BG_NAVY
        timeline = CueTimeline(self, "scene_06")

        self.set_camera_orientation(phi=62 * DEGREES, theta=-46 * DEGREES, zoom=0.88)

        header = make_scene_header("Summary: The Gradient Vector", "Compass for steepest instantaneous ascent")
        self.add_fixed_in_frame_mobjects(header)

        axes, axis_labels = create_3d_axes(
            x_range=(-2.0, 2.0, 1.0),
            y_range=(-2.0, 2.0, 1.0),
            z_range=(0.0, 10.0, 2.0),
            x_length=4.7,
            y_length=4.7,
            z_length=3.3,
        )
        grid_3d = build_base_grid_3d(axes, bound=1.75)
        xy_nums, z_nums = build_3d_axis_numbers(axes, xy_vals=(-1, 1, 2), z_vals=(2, 4, 6, 8))
        VGroup(axes, axis_labels, *xy_nums, *z_nums, grid_3d).shift([1.80, 1.40, -1.45])
        surface = build_paraboloid_surface(axes, resolution=(24, 24), fill_opacity=0.56)

        sample_pts = [
            (-1.2, -0.8), (1.2, -0.8), (-1.2, 0.8), (1.2, 0.8),
            (1.0, 1.0), (-1.0, 1.0), (1.4, 0.0), (-1.4, 0.0),
            (0.0, 1.1), (0.0, -1.1),
        ]
        arrows_3d = VGroup(
            *[
                Arrow(
                    axes.c2p(pt[0], pt[1], 0.0),
                    axes.c2p(pt[0] + 0.13 * gradient(*pt)[0], pt[1] + 0.13 * gradient(*pt)[1], 0.0),
                    buff=0,
                    color=GRADIENT_GOLD,
                    stroke_width=4.2,
                    tip_length=0.14,
                )
                for pt in sample_pts
            ]
        )

        # Compact 2D contour + vector field inset on the left
        mini_plane = NumberPlane(
            x_range=(-2.6, 2.6, 1.0),
            y_range=(-2.1, 2.1, 1.0),
            x_length=3.8,
            y_length=3.05,
            background_line_style={"stroke_color": "#1B2E48", "stroke_width": 0.9},
            axis_config={"color": AXIS_COLOR, "stroke_width": 1.5, "include_tip": True, "tip_length": 0.12},
        )
        mini_contours = VGroup(*build_contour_family_2d(mini_plane, levels=CONTOUR_LEVELS, highlight_c=3.0).values())
        mini_field = make_gradient_field_2d(mini_plane, sample_pts, scale=0.13, color=GRADIENT_GOLD)
        mini_title = Text("Contour Map + Vector Field", font=SANS_FONT, font_size=17, color=CONTOUR_CYAN, weight="BOLD")
        mini_inner = VGroup(mini_title, VGroup(mini_plane, mini_contours, mini_field)).arrange(DOWN, buff=0.10)
        mini_box = RoundedRectangle(
            corner_radius=0.14,
            width=mini_inner.width + 0.36,
            height=mini_inner.height + 0.28,
            fill_color=PANEL_DARK,
            fill_opacity=0.92,
            stroke_color=CONTOUR_CYAN,
            stroke_width=1.4,
        )
        mini_inner.move_to(mini_box.get_center())
        mini_panel = VGroup(mini_box, mini_inner).scale(0.90).move_to([-4.20, -1.78, 0.0])
        clamp_to_frame(mini_panel)

        vf_note = Text("Vector field: assigns ∇f(x, y) = (2x, 4y) to every point", font=SANS_FONT, font_size=17, color=GRADIENT_GOLD)
        vf_note.to_corner(DOWN + RIGHT, buff=0.42)

        def beat_s6_01(dur: float) -> None:
            self.add(axes, grid_3d, surface)
            self.add_fixed_orientation_mobjects(axis_labels[0], axis_labels[1], axis_labels[2], *xy_nums, *z_nums)
            self.add_fixed_in_frame_mobjects(mini_panel, vf_note)
            self.play(
                FadeIn(header), FadeIn(surface), FadeIn(grid_3d), FadeIn(axes), FadeIn(axis_labels),
                *[FadeIn(n) for n in xy_nums], *[FadeIn(n) for n in z_nums],
                FadeIn(arrows_3d), FadeIn(mini_panel), FadeIn(vf_note),
                run_time=max(2.4, dur * 0.38),
            )
            self.move_camera(theta=-36 * DEGREES, run_time=max(3.2, dur * 0.50))

        timeline.run_cue("S6_01", beat_s6_01, pre_wait=0.2, post_pause=0.35)

        # Cue S6_02: Sequential takeaways synced with active inset & 3D arrow pulses
        t1 = VGroup(
            Text("1. Built from partial derivatives:", font=SANS_FONT, font_size=19, color=GRADIENT_GOLD, weight="BOLD"),
            MathTex(r"\nabla f = (f_x, f_y)", font_size=28, color=TEXT_PRIMARY),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
        t2 = Text(
            "2. Direction gives steepest instantaneous increase\n    (perpendicular to smooth level curves when nonzero).",
            font=SANS_FONT,
            font_size=18,
            color=TEXT_PRIMARY,
            line_spacing=1.15,
        )
        t3 = Text(
            "3. Magnitude |∇f| gives the maximum directional rate.",
            font=SANS_FONT,
            font_size=18,
            color=CONTOUR_CYAN,
            weight="BOLD",
        )
        tk_content = VGroup(t1, t2, t3).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        tk_box = RoundedRectangle(
            corner_radius=0.14,
            width=max(tk_content.width + 0.44, 5.2),
            height=tk_content.height + 0.36,
            fill_color=PANEL_DARK,
            fill_opacity=0.92,
            stroke_color=GRADIENT_GOLD,
            stroke_width=1.6,
        )
        tk_content.move_to(tk_box.get_center())
        tk_panel = VGroup(tk_box, tk_content).move_to([-4.05, 1.48, 0.0])
        clamp_to_frame(tk_panel)

        def beat_s6_02(dur: float) -> None:
            self.add_fixed_in_frame_mobjects(tk_box, t1)
            self.play(FadeIn(tk_box), FadeIn(t1), run_time=max(2.4, dur * 0.24))
            self.add_fixed_in_frame_mobjects(t2)
            self.play(FadeIn(t2), Indicate(mini_field, color=GRADIENT_GOLD_BRIGHT, scale_factor=1.08), run_time=max(3.2, dur * 0.32))
            self.add_fixed_in_frame_mobjects(t3)
            self.play(FadeIn(t3), Indicate(arrows_3d, color=GRADIENT_GOLD_BRIGHT, scale_factor=1.06), run_time=max(2.8, dur * 0.28))

        timeline.run_cue("S6_02", beat_s6_02, pre_wait=0.0, post_pause=0.45)

        # Cue S6_03: Fade completely out of summary into clean full-screen academic credits frame
        c = DEFAULT_CREDITS
        c_title = Text("The Gradient Vector — Project Credits", font=SANS_FONT, font_size=30, color=GRADIENT_GOLD, weight="BOLD")
        c_lines = VGroup(
            Text(f"Course: {c.course}    |    Topic: {c.topic}", font=SANS_FONT, font_size=20, color=TEXT_PRIMARY),
            Text(
                f"Student: {c.student_name}    |    Enrollment ID: {c.enrollment_id}    |    Batch: {c.batch_section}",
                font=SANS_FONT,
                font_size=19,
                color=CONTOUR_CYAN,
            ),
            Text(f"Narration Audio: {c.narration_credit}", font=SANS_FONT, font_size=17, color=TEXT_SECONDARY),
            Text(f"Music: {c.music_credit}", font=SANS_FONT, font_size=17, color=TEXT_SECONDARY),
            Text(f"Software: {c.software_credit}", font=SANS_FONT, font_size=17, color=TEXT_SECONDARY),
            Text(f"Typography: {c.fonts_credit}", font=SANS_FONT, font_size=17, color=TEXT_SECONDARY),
            Text(f"AI Disclosure: {c.ai_disclosure}", font=SANS_FONT, font_size=16, color=TEXT_SECONDARY),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        c_card_inner = VGroup(c_title, c_lines).arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        c_box = RoundedRectangle(
            corner_radius=0.18,
            width=min(c_card_inner.width + 0.80, 12.8),
            height=c_card_inner.height + 0.70,
            fill_color=PANEL_DARK,
            fill_opacity=0.96,
            stroke_color=PANEL_BORDER,
            stroke_width=1.8,
        )
        c_card_inner.scale_to_fit_width(min(c_card_inner.width, c_box.width - 0.7))
        c_card_inner.move_to(c_box.get_center())
        credits_card = VGroup(c_box, c_card_inner).move_to([0.0, 0.0, 0.0])
        clamp_to_frame(credits_card)

        def beat_s6_03(dur: float) -> None:
            self.play(
                FadeOut(header), FadeOut(surface), FadeOut(grid_3d),
                FadeOut(axes), FadeOut(axis_labels), FadeOut(arrows_3d),
                *[FadeOut(n) for n in xy_nums], *[FadeOut(n) for n in z_nums],
                FadeOut(mini_panel), FadeOut(vf_note),
                FadeOut(tk_box), FadeOut(t1), FadeOut(t2), FadeOut(t3),
                run_time=max(0.85, dur * 0.16),
            )
            self.add_fixed_in_frame_mobjects(credits_card)
            self.play(FadeIn(credits_card), run_time=max(1.4, dur * 0.28))

        timeline.run_cue("S6_03", beat_s6_03, pre_wait=0.0, post_pause=2.0)
        self.play(FadeOut(credits_card), run_time=0.65)
        timeline.save()
