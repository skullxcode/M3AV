"""Scene 5: Interpretation — Numerical Example, Contours, and Zero-Gradient Caveat.

Completes exact evaluation at (1, 1) with triangle legs & distinct unit-vector highlight,
traces constant-height level curves dynamically, verifies perpendicularity, and illustrates min/max/saddle caveats.
"""

from __future__ import annotations

import math

from manim import (
    DEGREES,
    DOWN,
    LEFT,
    RIGHT,
    UP,
    WHITE,
    Axes,
    Circle,
    Create,
    DashedLine,
    DashedVMobject,
    Dot,
    FadeIn,
    FadeOut,
    Indicate,
    ManimColor,
    MathTex,
    NumberPlane,
    ParametricFunction,
    Polygon,
    RoundedRectangle,
    Surface,
    Text,
    ThreeDScene,
    Transform,
    VGroup,
    ValueTracker,
    Write,
    always_redraw,
)

from components.axes_helpers import build_3d_axis_numbers, create_3d_axes
from components.palette import (
    AXIS_COLOR,
    BG_NAVY,
    CONTOUR_CYAN,
    CONTOUR_HIGHLIGHT,
    GRADIENT_GOLD,
    GRADIENT_GOLD_BRIGHT,
    ORIGIN_CAVEAT_COLOR,
    PANEL_BORDER,
    PANEL_DARK,
    ROUTE_A_COLOR,
    ROUTE_B_COLOR,
    ROUTE_C_COLOR,
    ROUTE_NEG_COLOR,
    SLICE_X_CORAL,
    SLICE_Y_MINT,
    SURFACE_HIGH,
    SURFACE_LOW,
    SURFACE_MID,
    TANGENT_COLOR,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
)
from components.reusable_animations import CueTimeline
from components.surface_helpers import (
    build_base_grid_3d,
    build_contour_ellipse_3d,
    build_contour_family_2d,
)
from components.typography import clamp_to_frame, make_pill_label, make_scene_header
from components.vector_helpers import (
    make_2d_vector,
    make_gradient_field_2d,
    make_right_angle_between_vectors,
)
from config import CONTOUR_LEVELS, SAMPLE_POINT, SANS_FONT
from math_core import contour_point, contour_tangent_at_point, gradient, normalized_gradient


class Scene05InterpretationContours(ThreeDScene):
    def construct(self) -> None:
        self.camera.background_color = BG_NAVY
        timeline = CueTimeline(self, "scene_05")
        self.set_camera_orientation(phi=62 * DEGREES, theta=-44 * DEGREES, zoom=0.88)

        header = make_scene_header(
            "Numerical Result, Contours, and Origin Caveat",
            "Checking f(x, y) = x² + 2y² at P(1, 1) and (0, 0)",
        )

        # Left coordinate plane for Part A — exact pixel match with end of Scene 4
        plane_a = NumberPlane(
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
        plane_a.move_to([-3.65, -0.45, 0.0])
        ax_lbl = MathTex("x", font_size=26, color=TEXT_PRIMARY).next_to(plane_a.c2p(4.4, 0.0), RIGHT, buff=0.08)
        ay_lbl = MathTex("y", font_size=26, color=TEXT_PRIMARY).next_to(plane_a.c2p(0.0, 5.6), UP, buff=0.08)

        dot_p = Dot(plane_a.c2p(*SAMPLE_POINT), radius=0.075, color=GRADIENT_GOLD)
        lbl_p = make_pill_label(MathTex("P(1,1)", font_size=21, color=GRADIENT_GOLD), pad_x=0.12, pad_y=0.06)
        lbl_p.next_to(dot_p, UP * 0.40 + LEFT * 0.45, buff=0.05)
        grad_arrow = make_2d_vector(plane_a, SAMPLE_POINT, gradient(*SAMPLE_POINT), color=GRADIENT_GOLD, stroke_width=5.0)

        # Seamless entry from Scene 4 final frame
        self.add_fixed_in_frame_mobjects(plane_a, ax_lbl, ay_lbl, dot_p, lbl_p, grad_arrow)

        # Dashed triangle legs showing (2, 4) -> sqrt(2^2 + 4^2) = sqrt(20)
        tri_dx = DashedLine(plane_a.c2p(1.0, 1.0), plane_a.c2p(3.0, 1.0), color=SLICE_X_CORAL, stroke_width=2.4)
        tri_dy = DashedLine(plane_a.c2p(3.0, 1.0), plane_a.c2p(3.0, 5.0), color=SLICE_Y_MINT, stroke_width=2.4)
        tri_dx_lbl = MathTex("2", font_size=20, color=SLICE_X_CORAL).next_to(tri_dx, DOWN, buff=0.06)
        tri_dy_lbl = MathTex("4", font_size=20, color=SLICE_Y_MINT).next_to(tri_dy, RIGHT, buff=0.06)

        right_x = 3.05

        # Cue S5_01: Gradient (2,4) & Magnitude with right triangle geometry
        num_eq1 = MathTex(r"\nabla f(1,1) = (2, 4)", font_size=33, color=GRADIENT_GOLD)
        num_eq2 = MathTex(
            r"|\nabla f(1,1)| = \sqrt{2^2 + 4^2} = \sqrt{20} = 2\sqrt{5} \approx 4.472",
            font_size=27,
            color=TEXT_PRIMARY,
        )
        num_box_grp = VGroup(num_eq1, num_eq2).arrange(DOWN, aligned_edge=LEFT, buff=0.16).move_to([right_x, 2.05, 0.0])

        def beat_s5_01(dur: float) -> None:
            self.add_fixed_in_frame_mobjects(header, tri_dx, tri_dx_lbl, tri_dy, tri_dy_lbl, num_eq1)
            self.play(
                FadeIn(header),
                Write(num_eq1),
                Create(tri_dx), FadeIn(tri_dx_lbl),
                Create(tri_dy), FadeIn(tri_dy_lbl),
                Indicate(grad_arrow, color=GRADIENT_GOLD_BRIGHT, scale_factor=1.06),
                run_time=max(3.0, dur * 0.48),
            )
            self.add_fixed_in_frame_mobjects(num_eq2)
            self.play(
                Write(num_eq2),
                Indicate(num_eq2, color=GRADIENT_GOLD_BRIGHT, scale_factor=1.04),
                run_time=max(2.4, dur * 0.36),
            )

        timeline.run_cue("S5_01", beat_s5_01, pre_wait=0.15, post_pause=0.35)

        # Cue S5_02: Normalized steepest ascent vector u_max with bright distinct tip marker
        u_max = normalized_gradient(*SAMPLE_POINT)
        u_arrow = make_2d_vector(plane_a, SAMPLE_POINT, u_max, color=CONTOUR_CYAN, stroke_width=5.8)
        u_tip_dot = Dot(plane_a.c2p(1.0 + u_max[0], 1.0 + u_max[1]), radius=0.055, color=WHITE)
        norm_eq = MathTex(
            r"\mathbf{u}_{\max} = \left(\frac{1}{\sqrt{5}}, \frac{2}{\sqrt{5}}\right) \approx (0.447, 0.894)",
            font_size=27,
            color=CONTOUR_CYAN,
        ).move_to([right_x, 1.05, 0.0])

        def beat_s5_02(dur: float) -> None:
            self.add_fixed_in_frame_mobjects(u_arrow, u_tip_dot, norm_eq)
            self.play(
                FadeOut(tri_dx), FadeOut(tri_dy), FadeOut(tri_dx_lbl), FadeOut(tri_dy_lbl),
                Create(u_arrow), FadeIn(u_tip_dot), Write(norm_eq),
                run_time=max(3.4, dur * 0.50),
            )
            self.play(Indicate(u_arrow, color=CONTOUR_HIGHLIGHT, scale_factor=1.10), run_time=min(0.8, dur * 0.12))

        timeline.run_cue("S5_02", beat_s5_02, pre_wait=0.0, post_pause=0.35)

        # Cue S5_03: Aligned 3-column comparison table & progressive unit vector pulses
        arr_east = make_2d_vector(plane_a, SAMPLE_POINT, (1.0, 0.0), scale=0.85, color=ROUTE_A_COLOR, stroke_width=4.2)
        arr_north = make_2d_vector(plane_a, SAMPLE_POINT, (0.0, 1.0), scale=0.85, color=ROUTE_B_COLOR, stroke_width=4.2)
        arr_opp = make_2d_vector(plane_a, SAMPLE_POINT, (-u_max[0], -u_max[1]), scale=0.85, color=ROUTE_NEG_COLOR, stroke_width=4.2)

        table_title = Text("Instantaneous Rates at (1, 1)  (height / unit xy-distance)", font=SANS_FONT, font_size=16, color=TEXT_SECONDARY)
        col_dir = VGroup(
            Text("Direction", font=SANS_FONT, font_size=16, color=TEXT_SECONDARY, weight="BOLD"),
            Text("Positive x", font=SANS_FONT, font_size=17, color=ROUTE_A_COLOR),
            Text("Positive y", font=SANS_FONT, font_size=17, color=ROUTE_B_COLOR),
            Text("Opposite grad", font=SANS_FONT, font_size=17, color=ROUTE_NEG_COLOR),
            Text("Gradient dir", font=SANS_FONT, font_size=17, color=ROUTE_C_COLOR, weight="BOLD"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        col_vec = VGroup(
            Text("Unit vector", font=SANS_FONT, font_size=16, color=TEXT_SECONDARY, weight="BOLD"),
            Text("(1, 0)", font=SANS_FONT, font_size=17, color=ROUTE_A_COLOR),
            Text("(0, 1)", font=SANS_FONT, font_size=17, color=ROUTE_B_COLOR),
            Text("(-0.447, -0.894)", font=SANS_FONT, font_size=17, color=ROUTE_NEG_COLOR),
            Text("(0.447, 0.894)", font=SANS_FONT, font_size=17, color=ROUTE_C_COLOR, weight="BOLD"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        col_rate = VGroup(
            Text("Rate", font=SANS_FONT, font_size=16, color=TEXT_SECONDARY, weight="BOLD"),
            Text("2.000", font=SANS_FONT, font_size=17, color=ROUTE_A_COLOR),
            Text("4.000", font=SANS_FONT, font_size=17, color=ROUTE_B_COLOR),
            Text("-4.472 (MIN)", font=SANS_FONT, font_size=17, color=ROUTE_NEG_COLOR),
            Text("+4.472 (MAX)", font=SANS_FONT, font_size=17, color=ROUTE_C_COLOR, weight="BOLD"),
        ).arrange(DOWN, aligned_edge=RIGHT, buff=0.12)
        grid_cols = VGroup(col_dir, col_vec, col_rate).arrange(RIGHT, aligned_edge=UP, buff=0.38)
        rows = VGroup(table_title, grid_cols).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        t_box = RoundedRectangle(
            corner_radius=0.14,
            width=rows.width + 0.44,
            height=rows.height + 0.34,
            fill_color=PANEL_DARK,
            fill_opacity=0.92,
            stroke_color=PANEL_BORDER,
            stroke_width=1.5,
        )
        rows.move_to(t_box.get_center())
        table_panel = VGroup(t_box, rows).move_to([right_x, -1.35, 0.0])
        clamp_to_frame(table_panel)

        def beat_s5_03(dur: float) -> None:
            self.add_fixed_in_frame_mobjects(
                t_box, table_title,
                col_dir[0], col_vec[0], col_rate[0],
                arr_east, col_dir[1], col_vec[1], col_rate[1],
            )
            self.play(
                FadeIn(t_box), FadeIn(table_title),
                FadeIn(col_dir[0]), FadeIn(col_vec[0]), FadeIn(col_rate[0]),
                Create(arr_east), FadeIn(col_dir[1]), FadeIn(col_vec[1]), FadeIn(col_rate[1]),
                run_time=max(2.0, dur * 0.22),
            )
            self.add_fixed_in_frame_mobjects(arr_north, col_dir[2], col_vec[2], col_rate[2])
            self.play(Create(arr_north), FadeIn(col_dir[2]), FadeIn(col_vec[2]), FadeIn(col_rate[2]), run_time=max(2.0, dur * 0.22))
            self.add_fixed_in_frame_mobjects(arr_opp, col_dir[3], col_vec[3], col_rate[3])
            self.play(Create(arr_opp), FadeIn(col_dir[3]), FadeIn(col_vec[3]), FadeIn(col_rate[3]), run_time=max(2.0, dur * 0.22))
            self.add_fixed_in_frame_mobjects(col_dir[4], col_vec[4], col_rate[4])
            self.play(
                FadeIn(col_dir[4]), FadeIn(col_vec[4]), FadeIn(col_rate[4]),
                Indicate(u_arrow, color=GRADIENT_GOLD_BRIGHT, scale_factor=1.10),
                run_time=max(2.0, dur * 0.22),
            )

        timeline.run_cue("S5_03", beat_s5_03, pre_wait=0.0, post_pause=0.45)

        # Part B: 3D horizontal bowl slices dropping vertically -> flat contour map + perpendicularity
        axes_3d, axis_labels_3d = create_3d_axes(
            x_range=(-3.0, 3.0, 1.0),
            y_range=(-2.3, 2.3, 1.0),
            z_range=(0.0, 9.2, 2.0),
            x_length=4.5,
            y_length=3.5,
            z_length=3.0,
        )
        grid_3d = build_base_grid_3d(axes_3d, bound=1.75)
        xy_nums_3d, z_nums_3d = build_3d_axis_numbers(axes_3d, xy_vals=(-1, 1, 2), z_vals=(2, 4, 6, 8))
        VGroup(axes_3d, axis_labels_3d, *xy_nums_3d, *z_nums_3d, grid_3d).shift([-2.15, -2.10, -0.75])
        surface_3d = Surface(
            lambda r, th: axes_3d.c2p(
                math.sqrt(8.4) * r * math.cos(th),
                math.sqrt(4.2) * r * math.sin(th),
                8.4 * r * r,
            ),
            u_range=[0.0, 1.0],
            v_range=[0.0, 2.0 * math.pi],
            resolution=(18, 32),
            should_make_jagged=False,
        )
        surface_3d.set_fill_by_value(
            axes=axes_3d,
            colorscale=[(ManimColor(SURFACE_LOW), 0.0), (ManimColor(SURFACE_MID), 3.2), (ManimColor(SURFACE_HIGH), 8.4)],
            axis=2,
        )
        surface_3d.set_style(fill_opacity=0.46, stroke_color="#29527A", stroke_width=0.5)

        slice_plane_z3 = Polygon(
            axes_3d.c2p(-2.5, -1.9, 3.0),
            axes_3d.c2p(2.5, -1.9, 3.0),
            axes_3d.c2p(2.5, 1.9, 3.0),
            axes_3d.c2p(-2.5, 1.9, 3.0),
            color=CONTOUR_HIGHLIGHT,
            fill_color=CONTOUR_CYAN,
            fill_opacity=0.14,
            stroke_width=1.4,
        )
        rings_lifted = VGroup(
            *[
                build_contour_ellipse_3d(
                    axes_3d,
                    c,
                    z_level=c,
                    color=CONTOUR_HIGHLIGHT if c == 3.0 else CONTOUR_CYAN,
                    stroke_width=3.6 if c == 3.0 else 2.2,
                )
                for c in CONTOUR_LEVELS
            ]
        )
        rings_falling = rings_lifted.copy()
        rings_dropped = VGroup(
            *[
                build_contour_ellipse_3d(
                    axes_3d,
                    c,
                    z_level=0.0,
                    color=CONTOUR_HIGHLIGHT if c == 3.0 else CONTOUR_CYAN,
                    stroke_width=3.6 if c == 3.0 else 2.2,
                )
                for c in CONTOUR_LEVELS
            ]
        )
        drop_guides = VGroup(
            *[
                DashedVMobject(
                    ParametricFunction(
                        lambda s, pt=pt: axes_3d.c2p(pt[0], pt[1], (1.0 - s) * pt[2]),
                        t_range=[0.0, 1.0, 0.1],
                        color=CONTOUR_HIGHLIGHT if abs(pt[2] - 3.0) < 0.1 else CONTOUR_CYAN,
                        stroke_width=1.8,
                    ),
                    num_dashes=7,
                )
                for pt in ((1.0, 1.0, 3.0), (-math.sqrt(5.0), 0.0, 5.0), (math.sqrt(8.0), 0.0, 8.0))
            ]
        )

        plane_b = NumberPlane(
            x_range=(-3.1, 3.1, 1.0),
            y_range=(-2.4, 2.4, 1.0),
            x_length=6.2,
            y_length=4.8,
            background_line_style={"stroke_color": "#1B2E48", "stroke_width": 1.0},
            axis_config={
                "color": AXIS_COLOR,
                "stroke_width": 2.0,
                "include_tip": True,
                "tip_length": 0.14,
                "include_numbers": True,
                "font_size": 15,
                "decimal_number_config": {"num_decimal_places": 0, "color": AXIS_COLOR},
            },
        )
        plane_b.move_to([-3.25, -0.35, 0.0])
        bx_lbl = MathTex("x", font_size=24, color=TEXT_PRIMARY).next_to(plane_b.c2p(3.1, 0.0), RIGHT, buff=0.08)
        by_lbl = MathTex("y", font_size=24, color=TEXT_PRIMARY).next_to(plane_b.c2p(0.0, 2.4), UP, buff=0.08)

        contours = build_contour_family_2d(plane_b, levels=CONTOUR_LEVELS, highlight_c=3.0)
        contour_labels = VGroup()
        label_angles = {
            1.0: math.radians(-125),
            2.0: math.radians(150),
            3.0: math.radians(115),
            5.0: math.radians(-140),
            8.0: math.radians(132),
        }
        for c_val, ang in label_angles.items():
            lx, ly = contour_point(c_val, ang)
            raw_lbl = MathTex(f"c={int(c_val)}", font_size=17, color=CONTOUR_HIGHLIGHT if c_val == 3.0 else CONTOUR_CYAN)
            pill = make_pill_label(raw_lbl, pad_x=0.10, pad_y=0.06, bg_opacity=0.88)
            pill.move_to(plane_b.c2p(lx, ly))
            if c_val == 8.0:
                pill.shift([-0.34, 0.24, 0.0])
            elif c_val == 5.0:
                pill.shift([-0.30, -0.20, 0.0])
            elif c_val == 3.0:
                pill.shift([-0.14, 0.22, 0.0])
            elif c_val == 2.0:
                pill.shift([-0.24, 0.16, 0.0])
            else:
                pill.shift([-0.18, -0.18, 0.0])
            contour_labels.add(pill)

        dot_pb = Dot(plane_b.c2p(*SAMPLE_POINT), radius=0.075, color=GRADIENT_GOLD)
        lbl_pb = make_pill_label(MathTex("(1,1)", font_size=20, color=GRADIENT_GOLD), pad_x=0.10, pad_y=0.06)
        lbl_pb.next_to(dot_pb, UP * 0.35 + LEFT * 0.45, buff=0.06)

        right_b_x = 3.45
        c_title = Text("Level Curves (Contours)", font=SANS_FONT, font_size=21, color=CONTOUR_CYAN, weight="BOLD")
        c_sub2 = Text("Ellipses: x² + 2y² = c (constant height c)\nContour c = 3 passes through (1, 1)", font=SANS_FONT, font_size=17, color=TEXT_PRIMARY, line_spacing=1.18)
        contour_hdr = VGroup(c_title, c_sub2).arrange(DOWN, aligned_edge=LEFT, buff=0.10).move_to([right_b_x, 1.95, 0.0])

        t0_c3 = math.atan2(math.sqrt(2.0), 1.0)
        walker_t = ValueTracker(t0_c3 + math.radians(45.0))
        contour_walker = always_redraw(lambda: Dot(plane_b.c2p(*contour_point(3.0, walker_t.get_value())), radius=0.065, color=CONTOUR_HIGHLIGHT))

        def beat_s5_04(dur: float) -> None:
            self.play(
                FadeOut(plane_a), FadeOut(ax_lbl), FadeOut(ay_lbl), FadeOut(dot_p), FadeOut(lbl_p),
                FadeOut(grad_arrow), FadeOut(u_arrow), FadeOut(u_tip_dot), FadeOut(arr_east), FadeOut(arr_north), FadeOut(arr_opp),
                FadeOut(num_box_grp), FadeOut(norm_eq), FadeOut(table_panel),
                run_time=min(0.6, dur * 0.06),
            )
            self.add(axes_3d, grid_3d, surface_3d)
            self.add_fixed_orientation_mobjects(axis_labels_3d[0], axis_labels_3d[1], axis_labels_3d[2], *xy_nums_3d, *z_nums_3d)
            self.add_fixed_in_frame_mobjects(contour_hdr)
            self.play(
                FadeIn(axes_3d), FadeIn(grid_3d), FadeIn(surface_3d),
                FadeIn(axis_labels_3d), *[FadeIn(n) for n in xy_nums_3d], *[FadeIn(n) for n in z_nums_3d],
                FadeIn(slice_plane_z3), FadeIn(contour_hdr),
                *[Create(r) for r in rings_lifted],
                run_time=max(2.0, dur * 0.22),
            )
            self.add(rings_falling)
            self.play(
                Create(drop_guides),
                Transform(rings_falling, rings_dropped),
                run_time=max(2.2, dur * 0.23),
            )
            self.add_fixed_in_frame_mobjects(plane_b, bx_lbl, by_lbl, *contours.values(), contour_labels)
            self.play(
                FadeOut(axes_3d), FadeOut(grid_3d), FadeOut(surface_3d), FadeOut(slice_plane_z3),
                FadeOut(axis_labels_3d), *[FadeOut(n) for n in xy_nums_3d], *[FadeOut(n) for n in z_nums_3d],
                FadeOut(rings_lifted), FadeOut(rings_falling), FadeOut(drop_guides),
                FadeIn(plane_b), FadeIn(bx_lbl), FadeIn(by_lbl),
                FadeIn(VGroup(*contours.values())), FadeIn(contour_labels),
                run_time=max(1.4, dur * 0.14),
            )
            self.add_fixed_in_frame_mobjects(contour_walker)
            self.play(
                FadeIn(contour_walker),
                walker_t.animate.set_value(t0_c3),
                run_time=max(2.4, dur * 0.24),
            )
            contour_walker.clear_updaters()
            self.add_fixed_in_frame_mobjects(dot_pb, lbl_pb)
            self.play(FadeOut(contour_walker), FadeIn(dot_pb), FadeIn(lbl_pb), run_time=max(1.0, dur * 0.10))

        timeline.run_cue("S5_04", beat_s5_04, pre_wait=0.0, post_pause=0.35)

        # Cue S5_05: Tangent direction v = (2, -1) along c = 3
        t_vec = contour_tangent_at_point(*SAMPLE_POINT)
        tan_arrow = make_2d_vector(plane_b, SAMPLE_POINT, t_vec, scale=0.55, color=TANGENT_COLOR, stroke_width=4.4)
        tan_lbl = make_pill_label(MathTex(r"\mathbf{v}=(2,-1)", font_size=20, color=TANGENT_COLOR), pad_x=0.12, pad_y=0.06)
        tan_lbl.next_to(tan_arrow.get_end(), DOWN * 0.32 + RIGHT * 0.12, buff=0.06)

        tan_title = Text("Tangent Direction  v = (2, -1)", font=SANS_FONT, font_size=20, color=TANGENT_COLOR, weight="BOLD")
        tan_sub2 = Text("Height stays constant along c = 3,\nso the directional derivative is 0.", font=SANS_FONT, font_size=17, color=TEXT_SECONDARY, line_spacing=1.18)
        tan_hdr = VGroup(tan_title, tan_sub2).arrange(DOWN, aligned_edge=LEFT, buff=0.10).move_to([right_b_x, 0.25, 0.0])

        def beat_s5_05(dur: float) -> None:
            self.add_fixed_in_frame_mobjects(tan_arrow, tan_lbl, tan_hdr)
            self.play(Create(tan_arrow), FadeIn(tan_lbl), FadeIn(tan_hdr), run_time=max(3.6, dur * 0.56))

        timeline.run_cue("S5_05", beat_s5_05, pre_wait=0.0, post_pause=0.35)

        # Cue S5_06: Gradient (2,4) + orthogonality check + RightAngle + non-radial check
        grad_b_arrow = make_2d_vector(plane_b, SAMPLE_POINT, gradient(*SAMPLE_POINT), scale=0.35, color=GRADIENT_GOLD, stroke_width=5.0)
        grad_b_lbl = make_pill_label(MathTex(r"\nabla f=(2,4)", font_size=20, color=GRADIENT_GOLD), pad_x=0.10, pad_y=0.06)
        grad_b_lbl.next_to(grad_b_arrow.get_end(), UP * 0.3 + RIGHT * 0.2, buff=0.06)
        right_angle = make_right_angle_between_vectors(plane_b, SAMPLE_POINT, gradient(*SAMPLE_POINT), t_vec, length=0.22, color=TEXT_PRIMARY)

        radial_ray = DashedLine(plane_b.c2p(0.0, 0.0), plane_b.c2p(1.75, 1.75), color="#6F8AB0", stroke_width=2.0)
        radial_lbl = make_pill_label(
            Text("radial (1,1) ≠ ∇f", font=SANS_FONT, font_size=13, color="#9AB3D4"),
            pad_x=0.08,
            pad_y=0.04,
            bg_opacity=0.88,
        ).next_to(plane_b.c2p(1.75, 1.75), RIGHT, buff=0.08)

        ortho_eq = MathTex(r"(2, 4)\cdot(2, -1) = 4 - 4 = 0", font_size=32, color=GRADIENT_GOLD)
        ortho_txt = Text("Dot product = 0  ⇒  Perpendicular (orthogonal, 90°)", font=SANS_FONT, font_size=17, color=TEXT_PRIMARY, weight="BOLD")
        ortho_grp = VGroup(ortho_eq, ortho_txt).arrange(DOWN, aligned_edge=LEFT, buff=0.10)
        ortho_box = RoundedRectangle(
            corner_radius=0.12,
            width=max(ortho_grp.width + 0.44, 5.4),
            height=ortho_grp.height + 0.30,
            fill_color=PANEL_DARK,
            fill_opacity=0.92,
            stroke_color=GRADIENT_GOLD,
            stroke_width=1.6,
        )
        ortho_grp.move_to(ortho_box.get_center())
        ortho_panel = VGroup(ortho_box, ortho_grp).move_to([right_b_x, -1.55, 0.0])
        clamp_to_frame(ortho_panel)

        def beat_s5_06(dur: float) -> None:
            self.add_fixed_in_frame_mobjects(grad_b_arrow, grad_b_lbl, radial_ray, radial_lbl)
            self.play(
                Create(grad_b_arrow), FadeIn(grad_b_lbl),
                Create(radial_ray), FadeIn(radial_lbl),
                run_time=max(2.0, dur * 0.24),
            )
            self.add_fixed_in_frame_mobjects(ortho_box, ortho_eq)
            self.play(FadeIn(ortho_box), Write(ortho_eq), run_time=max(2.4, dur * 0.30))
            self.add_fixed_in_frame_mobjects(ortho_txt, right_angle)
            self.play(
                FadeIn(ortho_txt), Create(right_angle),
                Indicate(ortho_eq, color=GRADIENT_GOLD_BRIGHT, scale_factor=1.05),
                run_time=max(1.8, dur * 0.24),
            )

        timeline.run_cue("S5_06", beat_s5_06, pre_wait=0.0, post_pause=0.45)

        # Cue S5_07: Origin critical point + visual Min/Max/Saddle thumbnails (true 2D crossed saddle)
        ring_pts = [
            (0.8, 0.0), (-0.8, 0.0), (0.0, 0.6), (0.0, -0.6),
            (0.65, 0.35), (-0.65, 0.45), (0.65, -0.45), (-0.65, -0.45),
        ]
        small_field = make_gradient_field_2d(plane_b, ring_pts, scale=0.10, color=GRADIENT_GOLD)
        origin_dot = Dot(plane_b.c2p(0.0, 0.0), radius=0.085, color=ORIGIN_CAVEAT_COLOR)
        origin_ring = Circle(radius=0.28, color=ORIGIN_CAVEAT_COLOR, stroke_width=2.4).move_to(plane_b.c2p(0.0, 0.0))

        def make_crit_icon(kind: str) -> VGroup:
            ax = Axes(x_range=(-1.1, 1.1, 1.0), y_range=(-1.1, 1.1, 1.0), x_length=0.88, y_length=0.60, axis_config={"stroke_width": 0.9, "include_tip": False, "color": AXIS_COLOR})
            if kind == "min":
                c = ax.plot(lambda x: x**2 - 0.65, x_range=[-0.95, 0.95], color=SLICE_Y_MINT, stroke_width=2.6)
                lbl = Text("Min", font=SANS_FONT, font_size=13, color=SLICE_Y_MINT, weight="BOLD")
            elif kind == "max":
                c = ax.plot(lambda x: -x**2 + 0.65, x_range=[-0.95, 0.95], color=SLICE_X_CORAL, stroke_width=2.6)
                lbl = Text("Max", font=SANS_FONT, font_size=13, color=SLICE_X_CORAL, weight="BOLD")
            else:
                c_up = ax.plot(lambda x: 0.85 * x**2, x_range=[-0.95, 0.95], color=SLICE_Y_MINT, stroke_width=2.3)
                c_dn = ax.plot(lambda x: -0.85 * x**2, x_range=[-0.95, 0.95], color=SLICE_X_CORAL, stroke_width=2.3)
                c_dot = Dot(ax.c2p(0.0, 0.0), radius=0.04, color=ROUTE_NEG_COLOR)
                c = VGroup(c_up, c_dn, c_dot)
                lbl = Text("Saddle", font=SANS_FONT, font_size=13, color=ROUTE_NEG_COLOR, weight="BOLD")
            return VGroup(VGroup(ax, c), lbl).arrange(DOWN, buff=0.05)

        crit_icons = VGroup(make_crit_icon("min"), make_crit_icon("max"), make_crit_icon("saddle")).arrange(RIGHT, buff=0.38)
        caveat_eq = MathTex(r"\nabla f(0, 0) = (0, 0)", font_size=32, color=ORIGIN_CAVEAT_COLOR)
        caveat_body = Text(
            "Critical point (zero magnitude, no unique direction).\n"
            "Global minimum here since x² + 2y² ≥ 0 everywhere.\n"
            "Caveat: ∇f = (0,0) can mark min, max, or a saddle:",
            font=SANS_FONT,
            font_size=16,
            color=TEXT_PRIMARY,
            line_spacing=1.18,
        )
        cav_grp = VGroup(caveat_eq, caveat_body, crit_icons).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        cav_box = RoundedRectangle(
            corner_radius=0.14,
            width=max(cav_grp.width + 0.48, 5.4),
            height=cav_grp.height + 0.36,
            fill_color=PANEL_DARK,
            fill_opacity=0.94,
            stroke_color=ORIGIN_CAVEAT_COLOR,
            stroke_width=1.7,
        )
        cav_grp.move_to(cav_box.get_center())
        caveat_panel = VGroup(cav_box, cav_grp).move_to([right_b_x, -0.40, 0.0])
        clamp_to_frame(caveat_panel)

        def beat_s5_07(dur: float) -> None:
            self.play(
                FadeOut(contour_hdr), FadeOut(tan_hdr), FadeOut(ortho_panel),
                FadeOut(tan_arrow), FadeOut(tan_lbl), FadeOut(grad_b_arrow), FadeOut(grad_b_lbl),
                FadeOut(radial_ray), FadeOut(radial_lbl),
                FadeOut(right_angle), FadeOut(dot_pb), FadeOut(lbl_pb),
                run_time=max(0.8, dur * 0.12),
            )
            self.add_fixed_in_frame_mobjects(small_field, origin_dot, origin_ring, cav_box, caveat_eq, caveat_body)
            self.play(
                FadeIn(small_field), FadeIn(origin_dot, scale=1.4), Create(origin_ring),
                FadeIn(cav_box), Write(caveat_eq), FadeIn(caveat_body),
                run_time=max(2.4, dur * 0.30),
            )
            self.add_fixed_in_frame_mobjects(crit_icons)
            self.play(
                FadeIn(crit_icons),
                origin_ring.animate.scale(1.25),
                run_time=max(2.0, dur * 0.24),
            )
            self.play(
                Indicate(crit_icons[2], color=ROUTE_NEG_COLOR, scale_factor=1.10),
                run_time=min(0.9, dur * 0.10),
            )

        timeline.run_cue("S5_07", beat_s5_07, pre_wait=0.0, post_pause=0.60)
        self.play(*[FadeOut(m) for m in list(self.mobjects) if not isinstance(m, ValueTracker)], run_time=0.45)
        timeline.save()
