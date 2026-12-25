import turtle as turtle_module
import random

# for finding color in picture we can use colorgram library
# import colorgram
#
# rgb_colors = []
# colors = colorgram.extract('hirst.jpg', 30)
# for color in colors:
#     r = color.rgb.r
#     g = color.rgb.g
#     b = color.rgb.b
#     new_color = (r, g, b)
#     rgb_colors.append(new_color)
#
# print(rgb_colors)
turtle_module.colormode(255)
tim = turtle_module.Turtle()
tim.speed("fastest")
tim.penup()
tim.hideturtle()
color_list =[(195, 164, 140), (246, 250, 253), (53, 169, 92), (126, 184, 145), (241, 221, 71), (240, 77, 112), (238, 81, 56), (119, 119, 70), (14, 43, 101), (54, 146, 39), (20, 106, 154), (150, 80, 126), (246, 169, 160), (198, 193, 33), (210, 142, 160), (16, 53, 116), (227, 213, 14), (154, 173, 192), (158, 210, 184), (243, 163, 182), (110, 121, 153), (47, 177, 181), (179, 189, 214)]

tim.setheading(225)
tim.forward(300)
tim.setheading(0)
number_of_dots = 100

for dot_count in range(1, number_of_dots + 1):
    tim.dot(20, random.choice(color_list))
    tim.forward(50)

    if dot_count % 10 == 0:
        tim.setheading(90)
        tim.forward(50)
        tim.setheading(180)
        tim.forward(500)
        tim.setheading(0)



screen = turtle_module.Screen()
screen.exitonclick()