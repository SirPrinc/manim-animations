import manim
from manim import *

class CreateShapes(Scene):
  def construct(self):
    ## creating a Manim Logo

    circle = Circle()
    circle.set_fill(color=GREEN,opacity=0.3)

    square = Square()
    square.set_fill(BLUE,opacity=0.3)

    triangle = Triangle()
    triangle.set_color(BLUE, 0.5)

    #circle.next_to(text, DOWN, 0.004)

    self.add(triangle)
    self.add(circle)
    self.add(square)

    