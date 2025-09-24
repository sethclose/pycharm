from turtle import Turtle

STARTING_POSITIONS = [(0,0), (-20,0), (-40,0)]
MOVE_DISTANCE = 20

class Snake:

    def __init__(self):
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]

    def create_snake(self):
        for position in STARTING_POSITIONS:
            self.add_segment(position)

    def add_segment(self, position):
        segment = Turtle("square")
        segment.color("white")
        segment.penup()
        segment.goto(position)
        self.segments.append(segment)

    def extend(self):
        self.add_segment(self.segments[-1].position())

    def move(self):
        for segment_index in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[segment_index - 1].xcor()
            new_y = self.segments[segment_index - 1].ycor()
            self.segments[segment_index].goto(new_x, new_y)
        self.head.fd(MOVE_DISTANCE)

    def up(self):
        direction = self.head.heading()
        if direction != 270:
            self.head.setheading(90)
    def down(self):
        direction = self.head.heading()
        if direction != 90:
            self.head.setheading(270)
    def left(self):
        direction = self.head.heading()
        if direction != 0:
            self.head.setheading(180)
    def right(self):
        direction = self.head.heading()
        if direction != 180:
            self.head.setheading(0)

    def hit_wall(self, width, height):
        if (abs(self.head.xcor()) > (width / 2) - 20
                or abs(self.head.ycor()) > (height / 2) - 20):
            return True
        return False

    def hit_snake(self):
        for segment in self.segments[1:]:
            if self.head.distance(segment) < 10:
                return True
        return False

    def reset_snake(self):
        for segment in self.segments:
            segment.goto(1000,1000)
        self.segments.clear()
        self.create_snake()
        self.head = self.segments[0]


