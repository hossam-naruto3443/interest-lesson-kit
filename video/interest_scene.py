# Manim Community scene: simple vs compound interest (EGP 10,000 at 10% for 10 years)
# Render: manim -qm interest_scene.py InterestScene
# Note: labels use LaTeX (MathTex). Arabic is kept in the documents, not in the video.
from manim import *

tpl = TexTemplate(
    documentclass=r"\documentclass[12pt]{article}",
    preamble=r"\usepackage{amsmath}\pagestyle{empty}",
)
config.tex_template = tpl

P, R, N = 10000, 0.10, 10
simple = lambda t: P * (1 + R * t)
comp = lambda t: P * (1 + R) ** t

BLUE_S, ORANGE_C = "#4FC3F7", "#FFB74D"


class InterestScene(Scene):
    def construct(self):
        self.camera.background_color = "#0F1724"
        title = MathTex(r"\text{Simple vs Compound Interest}", font_size=52)
        sub = MathTex(r"10{,}000\ \text{EGP}\ \cdot\ 10\%\ \text{per year}", font_size=36, color=GRAY_B)
        sub.next_to(title, DOWN, buff=0.4)
        self.play(Write(title), run_time=1.2)
        self.play(FadeIn(sub))
        self.wait(1)
        self.play(FadeOut(title), FadeOut(sub))

        ax = Axes(
            x_range=[0, N, 1], y_range=[0, 28000, 4000],
            x_length=8.2, y_length=4.6,
            axis_config={"color": GRAY_B, "include_numbers": False, "include_tip": False},
        ).to_edge(LEFT, buff=0.9).shift(DOWN * 0.45)
        xl = VGroup(*[MathTex(str(i), font_size=24, color=GRAY_B).next_to(ax.c2p(i, 0), DOWN, buff=0.15) for i in range(0, N + 1, 2)])
        yl = VGroup(*[MathTex(f"{v//1000}k", font_size=24, color=GRAY_B).next_to(ax.c2p(0, v), LEFT, buff=0.15) for v in range(0, 28001, 8000)])
        xt = MathTex(r"\text{years}", font_size=26, color=GRAY_B).next_to(ax, DOWN, buff=0.45)
        yt = MathTex(r"\text{EGP}", font_size=26, color=GRAY_B).next_to(ax.c2p(0, 28000), UP, buff=0.15)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(xt), FadeIn(yt))

        f1 = MathTex(r"A = P\,(1 + r\,t)", font_size=36, color=BLUE_S)
        f2 = MathTex(r"A = P\,(1 + r)^{t}", font_size=36, color=ORANGE_C)
        lab1 = MathTex(r"\text{Simple}", font_size=30, color=BLUE_S)
        lab2 = MathTex(r"\text{Compound}", font_size=30, color=ORANGE_C)
        panel = VGroup(VGroup(lab1, f1).arrange(DOWN, aligned_edge=LEFT, buff=0.15),
                       VGroup(lab2, f2).arrange(DOWN, aligned_edge=LEFT, buff=0.15)).arrange(DOWN, aligned_edge=LEFT, buff=0.6)
        panel.to_edge(RIGHT, buff=0.7).shift(UP * 1.4)

        g1 = ax.plot(simple, x_range=[0, N], color=BLUE_S, stroke_width=5)
        g2 = ax.plot(comp, x_range=[0, N], color=ORANGE_C, stroke_width=5)
        self.play(FadeIn(lab1), Write(f1))
        self.play(Create(g1), run_time=3)
        self.play(FadeIn(lab2), Write(f2))
        self.play(Create(g2), run_time=3)

        # year markers + values at year 5 and 10
        def marker(t, fn, col):
            return Dot(ax.c2p(t, fn(t)), color=col, radius=0.08)
        rows = []
        y_pos = DOWN * 0.9
        header = MathTex(r"\text{year}\quad \text{simple}\quad \text{compound}", font_size=28, color=GRAY_B)
        header.to_edge(RIGHT, buff=0.55).shift(DOWN * 0.3)
        self.play(FadeIn(header))
        prev = header
        for t in (1, 5, 10):
            d1, d2 = marker(t, simple, BLUE_S), marker(t, comp, ORANGE_C)
            row = MathTex(rf"{t}\qquad {simple(t):,.0f}\qquad {comp(t):,.0f}".replace(",", "{,}"), font_size=30)
            row.next_to(prev, DOWN, buff=0.35, aligned_edge=LEFT)
            self.play(FadeIn(d1, scale=2), FadeIn(d2, scale=2), Write(row), run_time=1.2)
            prev = row
            self.wait(0.4)

        gap = MathTex(r"\Delta = 5{,}937\ \text{EGP}", font_size=40, color=YELLOW)
        gap.next_to(prev, DOWN, buff=0.6, aligned_edge=LEFT)
        brace = BraceBetweenPoints(ax.c2p(N + 0.15, simple(N)), ax.c2p(N + 0.15, comp(N)), direction=RIGHT, color=YELLOW)
        self.play(GrowFromCenter(brace), Write(gap))
        self.wait(2.5)
