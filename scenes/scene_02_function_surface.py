"""Scene 2: Concept Introduction — From Two Inputs to a Surface.

Fluid visual introduction of f(x, y) = x^2 + 2y^2, domain, range,
live coordinate projection guides, and rising z-height stem distinguishing (1, 1) from (1, 1, 3).
"""

from __future__ import annotations

from manim import (
    DEGREES,
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Circle,
    Create,
    DashedVMobject,
    Dot3D,
    FadeIn,
    FadeOut,
    Line,
    MathTex,
    ParametricFunction,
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
    PANEL_DARK,
    SLICE_X_CORAL,
    SLICE_Y_MINT,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
)
from components.reusable_animations import CueTimeline
from components.surface_helpers import (
    build_base_grid_3d,
    build_paraboloid_surface,
    make_surface_point_marker,
)
from components.typography import clamp_to_frame, make_scene_header
from config import SANS_FONT
from math_core import f


class Scene02FunctionSurface(ThreeDScene):
    def construct(self) -> None:
        self.camera.background_color = BG_NAVY
        timeline = CueTimeline(self, "scene_02")

        self.set_camera_orientation(phi=0 * DEGREES, theta=-90 * DEGREES, zoom=0.90)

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

        # Shift all 3D world objects + numbers consistently so frame_center stays at origin
        init_shift = [2.25, -0.25, 0.0]
        stage_3d = VGroup(axes, axis_labels[0], axis_labels[1], axis_labels[2], *xy_nums, *z_nums, grid_3d)
        stage_3d.shift(init_shift)

        header = make_scene_header(
            "From Two Inputs to a Surface",
            "How a function of two variables creates a 3D landscape",
        )
        self.add_fixed_in_frame_mobjects(header)

        hud_x = -4.05

        # Cue S2_01: Flat coordinate plane + rule line + labeled axes ticks
        plane_badge = Text("INPUT PLANE (x, y)", font=SANS_FONT, font_size=18, color=CONTOUR_CYAN, weight="BOLD")
        plane_badge.to_corner(DOWN + RIGHT, buff=0.42)

        mv_title = Text("Multivariable Function", font=SANS_FONT, font_size=22, color=CONTOUR_CYAN, weight="BOLD")
        mv_sub = MathTex(r"(x, y) \;\longmapsto\; \text{one output } z = f(x, y)", font_size=28, color=TEXT_PRIMARY)
        mv_grp = VGroup(mv_title, mv_sub).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to([hud_x, 1.75, 0.0])
        clamp_to_frame(mv_grp)

        def beat_s2_01(dur: float) -> None:
            self.add(axes.x_axis, axes.y_axis, grid_3d)
            self.add_fixed_orientation_mobjects(axis_labels[0], axis_labels[1], *xy_nums)
            self.add_fixed_in_frame_mobjects(plane_badge, mv_grp)
            self.play(
                FadeIn(header),
                FadeIn(grid_3d),
                FadeIn(axes.x_axis),
                FadeIn(axes.y_axis),
                FadeIn(axis_labels[0]),
                FadeIn(axis_labels[1]),
                *[FadeIn(n) for n in xy_nums],
                FadeIn(plane_badge),
                FadeIn(mv_grp, shift=RIGHT * 0.12),
                run_time=max(2.6, dur * 0.65),
            )

        timeline.run_cue("S2_01", beat_s2_01, pre_wait=0.2, post_pause=0.3)

        # Cue S2_02: Movable ordered pair (x, y) with live coral/mint axis guide legs + HUD readout
        tx = ValueTracker(0.8)
        ty = ValueTracker(0.6)

        moving_input_dot = always_redraw(lambda: Dot3D(axes.c2p(tx.get_value(), ty.get_value(), 0.0), radius=0.075, color=CONTOUR_CYAN))
        x_guide = always_redraw(
            lambda: DashedVMobject(
                ParametricFunction(
                    lambda s: axes.c2p(tx.get_value(), s * ty.get_value(), 0.0),
                    t_range=[0.0, 1.0, 0.1],
                    color=SLICE_X_CORAL,
                    stroke_width=2.0,
                ),
                num_dashes=6,
            )
            if abs(ty.get_value()) > 0.05
            else VGroup()
        )
        y_guide = always_redraw(
            lambda: DashedVMobject(
                ParametricFunction(
                    lambda s: axes.c2p(s * tx.get_value(), ty.get_value(), 0.0),
                    t_range=[0.0, 1.0, 0.1],
                    color=SLICE_Y_MINT,
                    stroke_width=2.0,
                ),
                num_dashes=6,
            )
            if abs(tx.get_value()) > 0.05
            else VGroup()
        )

        pair_lbl = Text("Ordered pair  (x, y)  in the flat plane", font=SANS_FONT, font_size=19, color=TEXT_SECONDARY)
        live_xy = always_redraw(
            lambda: MathTex(
                rf"\text{{Input: }}\,({tx.get_value():.1f},\; {ty.get_value():.1f})",
                font_size=30,
                color=CONTOUR_CYAN,
            ).move_to([hud_x, 0.35, 0.0])
        )
        pair_lbl.move_to([hud_x, 0.85, 0.0])
        clamp_to_frame(pair_lbl)

        def beat_s2_02(dur: float) -> None:
            self.add(x_guide, y_guide, moving_input_dot)
            self.add_fixed_in_frame_mobjects(pair_lbl, live_xy)
            self.play(FadeIn(pair_lbl), FadeIn(live_xy), FadeIn(moving_input_dot), run_time=min(1.0, dur * 0.16))
            self.play(tx.animate.set_value(-1.0), ty.animate.set_value(0.8), run_time=max(2.2, dur * 0.38))
            self.play(tx.animate.set_value(1.0), ty.animate.set_value(1.0), run_time=max(2.0, dur * 0.35))

        timeline.run_cue("S2_02", beat_s2_02, pre_wait=0.0, post_pause=0.35)

        # Cue S2_03: Shift + tilt FIRST, reveal z-axis, then animate rising height stem from 0 -> 3!
        h_frac = ValueTracker(0.0)
        height_stem = always_redraw(
            lambda: Line(
                axes.c2p(tx.get_value(), ty.get_value(), 0.0),
                axes.c2p(tx.get_value(), ty.get_value(), max(0.01, h_frac.get_value() * f(tx.get_value(), ty.get_value()))),
                color=GRADIENT_GOLD,
                stroke_width=4.4,
            )
            if h_frac.get_value() > 0.01
            else VGroup()
        )
        moving_surf_dot = always_redraw(
            lambda: Dot3D(
                axes.c2p(tx.get_value(), ty.get_value(), h_frac.get_value() * f(tx.get_value(), ty.get_value())),
                radius=0.08,
                color=GRADIENT_GOLD,
            )
        )
        height_badge = Text("OUTPUT / HEIGHT  z = f(x, y)", font=SANS_FONT, font_size=18, color=GRADIENT_GOLD, weight="BOLD")
        height_badge.next_to(plane_badge, UP, aligned_edge=RIGHT, buff=0.10)
        scalar_note = Text(
            "Scalar output: a single number plotted as vertical height",
            font=SANS_FONT,
            font_size=18,
            color=SLICE_Y_MINT,
        ).move_to([hud_x, -0.35, 0.0])
        clamp_to_frame(scalar_note)

        def beat_s2_03(dur: float) -> None:
            delta_shift = [1.80 - 2.25, 1.40 - (-0.25), -1.45]
            self.play(stage_3d.animate.shift(delta_shift), run_time=min(0.6, dur * 0.09))
            self.move_camera(phi=62 * DEGREES, theta=-44 * DEGREES, run_time=max(2.0, dur * 0.32))
            self.add(axes.z_axis)
            self.add_fixed_orientation_mobjects(axis_labels[2], *z_nums)
            self.add(height_stem, moving_surf_dot)
            self.add_fixed_in_frame_mobjects(height_badge, scalar_note)
            self.play(
                FadeIn(axes.z_axis),
                FadeIn(axis_labels[2]),
                *[FadeIn(n) for n in z_nums],
                FadeIn(height_badge),
                FadeIn(scalar_note, shift=RIGHT * 0.12),
                h_frac.animate.set_value(1.0),
                run_time=max(2.2, dur * 0.38),
            )

        timeline.run_cue("S2_03", beat_s2_03, pre_wait=0.0, post_pause=0.35)

        # Cue S2_04: Formula f(x, y) = x^2 + 2y^2 + paraboloid grows smoothly across full cue
        surface = build_paraboloid_surface(axes, resolution=(26, 26), fill_opacity=0.68)
        formula_eq = MathTex(r"f(x, y) = x^2 + 2y^2", font_size=42, color=TEXT_PRIMARY)
        surf_sub = Text(
            "Graph / Surface: bowl-shaped elliptic paraboloid",
            font=SANS_FONT,
            font_size=18,
            color=TEXT_SECONDARY,
        )
        formula_grp = VGroup(formula_eq, surf_sub).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to([hud_x, 1.55, 0.0])
        clamp_to_frame(formula_grp)

        def beat_s2_04(dur: float) -> None:
            self.play(
                FadeOut(mv_grp),
                FadeOut(pair_lbl),
                FadeOut(live_xy),
                FadeOut(scalar_note),
                run_time=min(0.7, dur * 0.10),
            )
            self.add_fixed_in_frame_mobjects(formula_grp)
            self.play(
                Write(formula_eq), FadeIn(surf_sub),
                Create(surface, run_time=max(3.6, dur * 0.62)),
            )

        timeline.run_cue("S2_04", beat_s2_04, pre_wait=0.0, post_pause=0.45)

        # Cue S2_05: Domain & Range + camera gentle drift + minimum glow at (0,0,0)
        domain_tex = MathTex(r"\text{Domain: all real pairs } (x, y) \in \mathbb{R}^2", font_size=26, color=CONTOUR_CYAN)
        range_tex = MathTex(r"\text{Range: } z \ge 0 \quad (\text{squares } \ge 0)", font_size=26, color=SLICE_Y_MINT)
        win_note = Text("Displayed patch: x, y in [-1.75, 1.75]", font=SANS_FONT, font_size=15, color=TEXT_SECONDARY)
        dr_grp = VGroup(domain_tex, range_tex, win_note).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to([hud_x, 0.0, 0.0])
        clamp_to_frame(dr_grp)

        min_ring = Circle(radius=0.22, color=SLICE_Y_MINT, stroke_width=2.6)

        def beat_s2_05(dur: float) -> None:
            min_ring.move_to(axes.c2p(0.0, 0.0, 0.05))
            self.add_fixed_in_frame_mobjects(domain_tex, win_note)
            self.play(Write(domain_tex), FadeIn(win_note), run_time=max(1.8, dur * 0.34))
            self.add_fixed_in_frame_mobjects(range_tex)
            self.play(Write(range_tex), Create(min_ring), run_time=max(1.8, dur * 0.34))
            self.move_camera(theta=-36 * DEGREES, run_time=max(1.2, dur * 0.22))

        timeline.run_cue("S2_05", beat_s2_05, pre_wait=0.0, post_pause=0.40)

        # Cue S2_06: Exact sample evaluation Input (1, 1) vs Surface point (1, 1, 3)
        calc_tex = MathTex(r"f(1, 1) = 1^2 + 2(1)^2 = 3", font_size=32, color=GRADIENT_GOLD)
        l_input = Text("Input: (1, 1)   (flat xy-plane)", font=SANS_FONT, font_size=18, color=CONTOUR_CYAN, weight="BOLD")
        l_height = Text("Height: 3", font=SANS_FONT, font_size=18, color=TEXT_PRIMARY, weight="BOLD")
        l_surf = Text("Surface point: (1, 1, 3)   (3D graph)", font=SANS_FONT, font_size=18, color=GRADIENT_GOLD, weight="BOLD")
        sample_content = VGroup(calc_tex, l_input, l_height, l_surf).arrange(DOWN, aligned_edge=LEFT, buff=0.10)
        sample_box = RoundedRectangle(
            corner_radius=0.14,
            width=sample_content.width + 0.44,
            height=sample_content.height + 0.34,
            fill_color=PANEL_DARK,
            fill_opacity=0.90,
            stroke_color=GRADIENT_GOLD,
            stroke_width=1.6,
        )
        sample_content.move_to(sample_box.get_center())
        sample_panel = VGroup(sample_box, sample_content).move_to([hud_x, -1.95, 0.0])
        clamp_to_frame(sample_panel)

        def beat_s2_06(dur: float) -> None:
            self.add_fixed_in_frame_mobjects(sample_box, calc_tex)
            self.play(FadeOut(min_ring), FadeIn(sample_box), Write(calc_tex), run_time=max(1.8, dur * 0.28))
            self.add_fixed_in_frame_mobjects(l_input)
            self.play(FadeIn(l_input), run_time=max(1.2, dur * 0.18))
            self.add_fixed_in_frame_mobjects(l_height, l_surf)
            self.play(FadeIn(l_height), FadeIn(l_surf), run_time=max(1.8, dur * 0.28))

        timeline.run_cue("S2_06", beat_s2_06, pre_wait=0.0, post_pause=0.20)

        # Seamless 3D handoff to Scene 3: fade only HUD cards & settle camera to (-42°, 62°)
        s_dot_2d, s_stem, s_dot_3d = make_surface_point_marker(axes, 1.0, 1.0)
        for m in (x_guide, y_guide, moving_input_dot, height_stem, moving_surf_dot):
            m.clear_updaters()
        self.move_camera(phi=62 * DEGREES, theta=-42 * DEGREES, run_time=0.55)
        self.play(
            FadeOut(header),
            FadeOut(formula_grp),
            FadeOut(dr_grp),
            FadeOut(sample_panel),
            FadeOut(plane_badge),
            FadeOut(height_badge),
            FadeOut(x_guide),
            FadeOut(y_guide),
            FadeOut(moving_input_dot),
            FadeOut(height_stem),
            FadeOut(moving_surf_dot),
            FadeIn(s_dot_2d),
            FadeIn(s_stem),
            FadeIn(s_dot_3d),
            run_time=0.45,
        )
        self.wait(0.10)
        timeline.save()
