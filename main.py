import manim
from manim import *

class CreateShapes(Scene):
  def construct(self):
    ## this is a circle
    circle = Circle()
    circle.set_fill(BLUE, opacity=0.5)


    ## this is a square
    square = Square()
    square.set_fill(YELLOW, opacity=0.5) ## here we set some attributes for the square

    ## creating a line
    line = Line()
    line.set_color(BLUE)

    ## creating a dot
    dot = Dot()
    dot.set_color(WHITE)

    text = Text("This is my first manim scene.", font_size=20) ## creating a text
    text.set_color(GREEN) ## setting some attributes for the text

    text2 = Text("P.N.M", font_size=30)
    text2.set_color(WHITE)

    ## tamper the positions of the shapes
    square.next_to(circle, RIGHT, 0.5) ## self explanatory
    text.next_to(circle, DOWN, 0.5)
    line.next_to(dot, DOWN, 0.5)
    text2.next_to(circle, UP, 0.5)

    self.play(Create(circle))
    self.add(square)
    self.add(text)
    self.add(line)
    self.add(dot)

    