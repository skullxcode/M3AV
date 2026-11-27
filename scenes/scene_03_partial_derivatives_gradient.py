"""Scene 3: Visual Intuition — Partial Derivatives & the Gradient.

Dynamic camera panning highlights 1D cross-section slopes (f_x=2 vs f_y=4) with rise/run triangles,
merges both components via ReplacementTransform into nabla f = (2x, 4y), and traces the steep uphill step.
"""

from __future__ import annotations

from manim import (
    DEGREES,
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Arrow,
    Create,
    DashedLine,
    DashedVMobject,
    Dot,
    Dot3D,
    FadeIn,
    FadeOut,
    Indicate,
    Line3D,
    MathTex,
    NumberPlane,
    ParametricFunction,
    ReplacementTransform,
    RoundedRectangle,
    Text,
    ThreeDScene,
    VGroup,
    ValueTracker,
    Write,
    always_redraw,
)

from components.axes_helpers import build_3d_axis_numbers, create_3d_axes
from components.palette import (
    BG_NAVY,
    CONTOUR_CYAN,
    GRADIENT_GOLD,
    GRADIENT_GOLD_BRIGHT,
    PANEL_DARK,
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
    build_x_slice_objects,
    build_y_slice_objects,
    make_surface_point_marker,
)
from components.typography import clamp_to_frame, make_scene_header
from components.vector_helpers import make_2d_vector
from config import SAMPLE_POINT, SANS_FONT
from math_core import f, gradient, normalized_gradient


class Scene03PartialDerivativesGradient(ThreeDScene):
    def construct(self) -> None:
        self.camera.background_color = BG_NAVY
        timeline = CueTimeline(self, "scene_03")

        self.set_camera_orientation(phi=62 * DEGREES, theta=-42 * DEGREES, zoom=0.90)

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
        surface = build_paraboloid_surface(axes, resolution=(26, 26), fill_opacity=0.68)
        dot_2d, stem, dot_3d = make_surface_point_marker(axes, *SAMPLE_POINT)

        # Seamless continuation from Scene 2 final frame: world geometry already on screen
        self.add(axes, grid_3d, surface, dot_2d, stem, dot_3d)
        self.add_fixed_orientation_mobjects(axis_labels[0], axis_labels[1], axis_labels[2], *xy_nums, *z_nums)

        header = make_scene_header(
            "Partial Derivatives and the Gradient",
            "Building ∇f from two one-dimensional slices",
        )

        hud_x = -4.05

        # Cue S3_01: Surface + point (1,1,3) + clean instantaneous rate cue
        pt_badge = Text("Point (1, 1, 3) above input (1, 1)", font=SANS_FONT, font_size=18, color=GRADIENT_GOLD, weight="BOLD")
        pt_badge.to_corner(DOWN + RIGHT, buff=0.42)
        inst_title = Text("Instantaneous Rate at (1, 1)", font=SANS_FONT, font_size=22, color=CONTOUR_CYAN, weight="BOLD")
        inst_sub = Text("Hold one input fixed; vary one input at a time.", font=SANS_FONT, font_size=18, color=TEXT_PRIMARY)
        inst_grp = VGroup(inst_title, inst_sub).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([hud_x, 1.50, 0.0])
        clamp_to_frame(inst_grp)

        def beat_s3_01(dur: float) -> None:
            self.add_fixed_in_frame_mobjects(header, pt_badge, inst_grp)
            self.play(
                FadeIn(header),
                FadeIn(pt_badge),
                FadeIn(inst_grp, shift=RIGHT * 0.12),
                surface.animate.set_fill(opacity=0.52),
                Indicate(dot_3d, color=GRADIENT_GOLD_BRIGHT, scale_factor=1.30),
                run_time=max(2.2, dur * 0.45),
            )

        timeline.run_cue("S3_01", beat_s3_01, pre_wait=0.15, post_pause=0.35)

        # Cue S3_02: Camera pans to theta=-68° to clearly expose y=1 x-parabola slice
        x_plane, x_curve, x_tangent = build_x_slice_objects(axes, y_fixed=1.0, x_point=1.0)
        x_title = Text("y held constant  (y = 1)", font=SANS_FONT, font_size=21, color=SLICE_X_CORAL, weight="BOLD")
        x_sub = Text("Cross-section: keep y fixed, vary x", font=SANS_FONT, font_size=17, color=TEXT_SECONDARY)
        x_eq1 = MathTex(r"f(x, 1) = x^2 + 2(1)^2 = x^2 + 2", font_size=28, color=TEXT_PRIMARY)
        x_grp = VGroup(x_title, x_sub, x_eq1).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([hud_x, 1.45, 0.0])
        clamp_to_frame(x_grp)

        def beat_s3_02(dur: float) -> None:
            self.add_fixed_in_frame_mobjects(x_title, x_sub, x_eq1)
            self.move_camera(phi=64 * DEGREES, theta=-68 * DEGREES, run_time=max(2.2, dur * 0.36))
            self.play(
                FadeOut(inst_grp),
                axis_labels[1].animate.set_opacity(0.0),
                FadeIn(x_title),
                FadeIn(x_sub),
                Write(x_eq1),
                FadeIn(x_plane),
                Create(x_curve),
                run_time=max(2.8, dur * 0.46),
            )

        timeline.run_cue("S3_02", beat_s3_02, pre_wait=0.0, post_pause=0.35)

        # Cue S3_03: Tangent line + visual rise/run (+0.6 -> +1.2) triangle + df/dx = 2x -> 2
        x_run = Line3D(axes.c2p(1.0, 1.0, 3.0), axes.c2p(1.6, 1.0, 3.0), color=TEXT_PRIMARY, thickness=0.026)
        x_rise = Line3D(axes.c2p(1.6, 1.0, 3.0), axes.c2p(1.6, 1.0, 4.2), color="#FF8E7F", thickness=0.030)
        tan_def = Text("Tangent line slope at (1, 1, 3):", font=SANS_FONT, font_size=17, color=TEXT_SECONDARY)
        x_eq2 = MathTex(r"\frac{d}{dx}(x^2 + 2) = 2x", font_size=30, color=TEXT_PRIMARY)
        x_eq3 = MathTex(r"\frac{\partial f}{\partial x} = f_x(x, y) = 2x", font_size=30, color=SLICE_X_CORAL)
        x_eq4 = MathTex(r"f_x(1, 1) = 2", font_size=36, color=SLICE_X_CORAL)
        dx_grp = VGroup(tan_def, x_eq2, x_eq3, x_eq4).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to([hud_x, -0.75, 0.0])
        clamp_to_frame(dx_grp)

        def beat_s3_03(dur: float) -> None:
            self.play(Create(x_tangent), Create(x_run), Create(x_rise), run_time=max(1.8, dur * 0.25))
            self.add_fixed_in_frame_mobjects(tan_def, x_eq2)
            self.play(FadeIn(tan_def), Write(x_eq2), run_time=max(2.2, dur * 0.30))
            self.add_fixed_in_frame_mobjects(x_eq3, x_eq4)
            self.play(Write(x_eq3), Write(x_eq4), run_time=max(2.0, dur * 0.28))
            self.play(Indicate(x_eq4, color=GRADIENT_GOLD_BRIGHT, scale_factor=1.08), run_time=min(0.7, dur * 0.10))

        timeline.run_cue("S3_03", beat_s3_03, pre_wait=0.0, post_pause=0.45)

        # Cue S3_04: Sweep camera across bowl to theta=-18° to highlight steep y-slice (slope = 4)
        y_plane, y_curve, y_tangent = build_y_slice_objects(axes, x_fixed=1.0, y_point=1.0)
        y_run = Line3D(axes.c2p(1.0, 1.0, 3.0), axes.c2p(1.0, 1.5, 3.0), color=TEXT_PRIMARY, thickness=0.026)
        y_rise = Line3D(axes.c2p(1.0, 1.5, 3.0), axes.c2p(1.0, 1.5, 5.0), color="#6FF5D2", thickness=0.030)
        y_title = Text("x held constant  (x = 1)", font=SANS_FONT, font_size=21, color=SLICE_Y_MINT, weight="BOLD")
        y_eq1 = MathTex(r"f(1, y) = 1 + 2y^2", font_size=28, color=TEXT_PRIMARY)
        y_eq2 = MathTex(r"\frac{d}{dy}(1 + 2y^2) = 4y", font_size=30, color=TEXT_PRIMARY)
        y_eq3 = MathTex(r"\frac{\partial f}{\partial y} = f_y(x, y) = 4y", font_size=30, color=SLICE_Y_MINT)
        y_eq4 = MathTex(r"f_y(1, 1) = 4", font_size=36, color=SLICE_Y_MINT)
        y_grp = VGroup(y_title, y_eq1, y_eq2, y_eq3, y_eq4).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to([hud_x, 0.25, 0.0])
        clamp_to_frame(y_grp)

        def beat_s3_04(dur: float) -> None:
            self.play(
                FadeOut(x_plane), FadeOut(x_curve), FadeOut(x_tangent),
                FadeOut(x_run), FadeOut(x_rise),
                FadeOut(x_title), FadeOut(x_sub), FadeOut(x_eq1),
                FadeOut(tan_def), FadeOut(x_eq2), FadeOut(x_eq3), FadeOut(x_eq4),
                run_time=min(0.8, dur * 0.10),
            )
            self.move_camera(phi=62 * DEGREES, theta=-18 * DEGREES, run_time=max(2.0, dur * 0.26))
            self.add_fixed_in_frame_mobjects(y_title, y_eq1)
            self.play(
                axis_labels[1].animate.set_opacity(1.0),
                FadeIn(y_plane), Create(y_curve), FadeIn(y_title), Write(y_eq1),
                run_time=max(2.2, dur * 0.28),
            )
            self.add_fixed_in_frame_mobjects(y_eq2, y_eq3, y_eq4)
            self.play(
                Create(y_tangent), Create(y_run), Create(y_rise),
                Write(y_eq2), Write(y_eq3), Write(y_eq4),
                run_time=max(2.2, dur * 0.28),
            )
            self.play(Indicate(y_eq4, color=GRADIENT_GOLD_BRIGHT, scale_factor=1.08), run_time=min(0.7, dur * 0.09))

        timeline.run_cue("S3_04", beat_s3_04, pre_wait=0.0, post_pause=0.45)

        # Cue S3_05: Return camera cleanly to balanced theta=-42°, present Vector & Components pieces
        fx_pill = MathTex(r"f_x(1,1) = 2", font_size=34, color=SLICE_X_CORAL)
        fy_pill = MathTex(r"f_y(1,1) = 4", font_size=34, color=SLICE_Y_MINT)
        rates_pair = VGroup(fx_pill, fy_pill).arrange(RIGHT, buff=0.55).move_to([hud_x, 0.45, 0.0])
        vec_note_wrapped = Text(
            "Vector: magnitude + direction\nComponents: entries along x and y",
            font=SANS_FONT,
            font_size=19,
            color=TEXT_PRIMARY,
            line_spacing=1.2,
        ).move_to([hud_x, 1.55, 0.0])
        clamp_to_frame(vec_note_wrapped)

        def beat_s3_05(dur: float) -> None:
            self.play(
                FadeOut(y_plane), FadeOut(y_curve), FadeOut(y_tangent),
                FadeOut(y_run), FadeOut(y_rise),
                FadeOut(y_title), FadeOut(y_eq1), FadeOut(y_eq2), FadeOut(y_eq3), FadeOut(y_eq4),
                run_time=min(0.8, dur * 0.12),
            )
            self.move_camera(phi=62 * DEGREES, theta=-42 * DEGREES, run_time=max(2.0, dur * 0.35))
            self.add_fixed_in_frame_mobjects(vec_note_wrapped, rates_pair)
            self.play(FadeIn(vec_note_wrapped), FadeIn(rates_pair), run_time=max(2.0, dur * 0.35))

        timeline.run_cue("S3_05", beat_s3_05, pre_wait=0.0, post_pause=0.35)

        # Cue S3_06: Visibly merge fx & fy into nabla f = (2x, 4y) and (2, 4)
        grad_gen = MathTex(r"\nabla f(x,y) = (f_x, f_y) = (2x, 4y)", font_size=30, color=TEXT_PRIMARY)
        grad_pt = MathTex(r"\nabla f(1,1) = (2, 4)", font_size=36, color=GRADIENT_GOLD)
        comp_lbls = VGroup(
            Text("x-direction rate = 2", font=SANS_FONT, font_size=17, color=SLICE_X_CORAL),
            Text("y-direction rate = 4", font=SANS_FONT, font_size=17, color=SLICE_Y_MINT),
        ).arrange(RIGHT, buff=0.38)
        grad_panel = VGroup(grad_gen, grad_pt, comp_lbls).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to([hud_x, 1.35, 0.0])
        clamp_to_frame(grad_panel)

        def beat_s3_06(dur: float) -> None:
            self.play(FadeOut(vec_note_wrapped), run_time=min(0.6, dur * 0.09))
            self.add_fixed_in_frame_mobjects(grad_gen, comp_lbls)
            self.camera.add_fixed_in_frame_mobjects(grad_pt)
            self.play(
                ReplacementTransform(rates_pair, grad_pt),
                Write(grad_gen),
                FadeIn(comp_lbls),
                run_time=max(3.2, dur * 0.56),
            )
            self.play(Indicate(grad_pt, color=GRADIENT_GOLD_BRIGHT, scale_factor=1.08), run_time=min(0.7, dur * 0.10))

        timeline.run_cue("S3_06", beat_s3_06, pre_wait=0.0, post_pause=0.40)

        # Cue S3_07: Top-down xy-plane inset + flat z=0 arrow + animated climbing bead uphill!
        inset_plane = NumberPlane(
            x_range=(-0.5, 4.0, 1.0),
            y_range=(-0.5, 6.0, 1.0),
            x_length=3.3,
            y_length=4.2,
            background_line_style={"stroke_color": "#1D3452", "stroke_width": 1.0},
            axis_config={
                "color": "#7D98B8",
                "stroke_width": 1.8,
                "include_tip": True,
                "tip_length": 0.14,
                "include_numbers": True,
                "font_size": 14,
            },
        )
        inset_title = Text("Top-Down xy-Input Plane", font=SANS_FONT, font_size=17, color=CONTOUR_CYAN, weight="BOLD")
        inset_dot = Dot(inset_plane.c2p(1.0, 1.0), radius=0.06, color=GRADIENT_GOLD)
        inset_pt_lbl = MathTex("(1,1)", font_size=20, color=TEXT_PRIMARY).next_to(inset_dot, UP * 0.4 + LEFT * 0.4, buff=0.06)
        inset_arrow = make_2d_vector(inset_plane, (1.0, 1.0), gradient(*SAMPLE_POINT), scale=1.0, color=GRADIENT_GOLD, stroke_width=4.5)
        dx_line = DashedLine(inset_plane.c2p(1.0, 1.0), inset_plane.c2p(3.0, 1.0), color=SLICE_X_CORAL, stroke_width=2.5)
        dy_line = DashedLine(inset_plane.c2p(3.0, 1.0), inset_plane.c2p(3.0, 5.0), color=SLICE_Y_MINT, stroke_width=2.5)
        dx_txt = MathTex("+2", font_size=20, color=SLICE_X_CORAL).next_to(dx_line, DOWN, buff=0.06)
        dy_txt = MathTex("+4", font_size=20, color=SLICE_Y_MINT).next_to(dy_line, RIGHT, buff=0.06)
        inset_vec_lbl = MathTex(r"\nabla f(1,1)=(2,4)", font_size=20, color=GRADIENT_GOLD).next_to(inset_arrow.get_end(), UP + LEFT, buff=0.04)

        inset_core = VGroup(inset_plane, dx_line, dy_line, dx_txt, dy_txt, inset_dot, inset_pt_lbl, inset_arrow, inset_vec_lbl)
        inset_title.next_to(inset_core, UP, buff=0.10)
        inset_all = VGroup(inset_title, inset_core)
        inset_box = RoundedRectangle(
            corner_radius=0.14,
            width=inset_all.width + 0.36,
            height=inset_all.height + 0.30,
            fill_color=PANEL_DARK,
            fill_opacity=0.92,
            stroke_color=CONTOUR_CYAN,
            stroke_width=1.5,
        )
        inset_all.move_to(inset_box.get_center())
        inset_panel = VGroup(inset_box, inset_all).scale(0.84).move_to([hud_x, -1.72, 0.0])
        clamp_to_frame(inset_panel)

        dim_note = Text(
            "Gradient lives in the 2D xy-input plane\n(NOT a 3D surface-normal vector)",
            font=SANS_FONT,
            font_size=16,
            color=GRADIENT_GOLD,
            line_spacing=1.15,
        )
        dim_box = RoundedRectangle(
            corner_radius=0.10,
            width=dim_note.width + 0.32,
            height=dim_note.height + 0.22,
            fill_color=PANEL_DARK,
            fill_opacity=0.90,
            stroke_color=GRADIENT_GOLD,
            stroke_width=1.4,
        )
        dim_note.move_to(dim_box.get_center())
        dim_badge = VGroup(dim_box, dim_note).to_corner(UP + RIGHT, buff=0.42)

        g_vec = gradient(*SAMPLE_POINT)
        u_best = normalized_gradient(*SAMPLE_POINT)
        plane_grad_arrow = Arrow(
            axes.c2p(1.0, 1.0, 0.0),
            axes.c2p(1.0 + 0.28 * g_vec[0], 1.0 + 0.28 * g_vec[1], 0.0),
            buff=0,
            color=GRADIENT_GOLD,
            stroke_width=5.0,
            tip_length=0.18,
        )
        _, lifted_curve, drop_end = build_lifted_path_3d(axes, SAMPLE_POINT, g_vec, step_len=0.68, color=GRADIENT_GOLD)

        climb_s = ValueTracker(0.0)
        climb_bead_surf = always_redraw(
            lambda: Dot3D(
                axes.c2p(1.0 + climb_s.get_value() * u_best[0], 1.0 + climb_s.get_value() * u_best[1], f(1.0 + climb_s.get_value() * u_best[0], 1.0 + climb_s.get_value() * u_best[1])),
                radius=0.075,
                color=GRADIENT_GOLD,
            )
        )
        climb_bead_xy = always_redraw(
            lambda: Dot3D(
                axes.c2p(1.0 + climb_s.get_value() * u_best[0], 1.0 + climb_s.get_value() * u_best[1], 0.0),
                radius=0.06,
                color=CONTOUR_CYAN,
            )
        )

        def beat_s3_07(dur: float) -> None:
            self.play(grad_panel.animate.move_to([hud_x, 1.75, 0.0]), run_time=min(0.6, dur * 0.07))
            self.add_fixed_in_frame_mobjects(inset_panel, dim_badge)
            self.play(
                FadeIn(inset_box), FadeIn(inset_title), FadeIn(inset_plane), FadeIn(inset_dot), FadeIn(inset_pt_lbl),
                run_time=max(1.5, dur * 0.16),
            )
            self.play(
                Create(dx_line), FadeIn(dx_txt),
                Create(dy_line), FadeIn(dy_txt),
                Create(inset_arrow), FadeIn(inset_vec_lbl),
                run_time=max(2.2, dur * 0.24),
            )
            self.add(climb_bead_surf, climb_bead_xy)
            self.play(
                FadeIn(dim_badge),
                Create(plane_grad_arrow),
                Create(lifted_curve),
                FadeIn(drop_end),
                climb_s.animate.set_value(0.68),
                run_time=max(3.2, dur * 0.36),
            )

        timeline.run_cue("S3_07", beat_s3_07, pre_wait=0.0, post_pause=0.60)
        self.play(*[FadeOut(m) for m in list(self.mobjects) if not isinstance(m, ValueTracker)], run_time=0.45)
        timeline.save()
