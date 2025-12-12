from manim import *

class LatexExample(Scene):
  def construct(self):
    formula = MathTex(r"E = mc^2")
    self.play(Write(formula))
    self.wait()
