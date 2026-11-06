# def gradeMark(mark):
#
#     if mark >= 90:
#         return "A"
#     elif mark >= 80:
#         return "B"
#     elif mark >= 70:
#         return "C"
#     elif mark >= 60:
#         return "D"
#     else:
#         return "F"
#
# marks = [95, 90, 89.9, 80, 79.9, 70, 65, 60 ,59.5 ,0]
# for mark in marks:
#     print("Grade is", gradeMark(mark))
#
# mark = float(input("Enter mark: "))
# print("Grade is", gradeMark(mark))


# import turtle
#
#
# def draw_bar(t, height):
#     """Get turtle t to draw one bar of the given height and color-code it."""
#     # Determine the fill color based on the bar's height
#     if height >= 200:
#         t.fillcolor("red")
#     elif height >= 100:
#         t.fillcolor("yellow")
#     else:
#         t.fillcolor("green")
#
#     t.begin_fill()  # Start filling the bar
#     t.left(90)
#     t.forward(height)  # Draw the vertical side up
#     t.write(str(height))  # Write the numerical value at the top of the bar
#     t.right(90)
#     t.forward(40)  # Width of the bar
#     t.right(90)
#     t.forward(height)  # Draw the vertical side down
#     t.left(90)  # Reset orientation back to facing right
#     t.end_fill()  # Complete the fill
#     t.forward(10)  # Space out the next bar
#
#
# # Set up the window and the turtle
# wn = turtle.Screen()
# wn.setup(width=600, height=500)
# wn.title("Color-Coded Turtle Bar Chart with Labels")
# wn.bgcolor("lightgreen")  # Set the light green background
#
# tess = turtle.Turtle()
# tess.color("black")  # Outline color for the bars
# tess.pensize(2)
#
# # Sample dataset including values in all three ranges
# xs = [48, 117, 200, 240, 85, 160, 260, 95]
#
# # Position the turtle near the bottom-left corner
# tess.penup()
# tess.goto(-250, -150)
# tess.pendown()
#
# # Draw each bar in the list
# for v in xs:
#     draw_bar(tess, v)
#
# wn.mainloop()


# import turtle
#
#
# def draw_bar(t, height):
#
#     if height >= 200:
#         t.fillcolor("red")
#     elif height >= 100:
#         t.fillcolor("yellow")
#     else:
#         t.fillcolor("green")
#
#     t.begin_fill()
#
#     if height < 0:
#         t.write("  " + str(height))
#         t.left(90)
#         t.forward(height)
#     else:
#         t.left(90)
#         t.forward(height)
#         t.write("  " + str(height))
#
#     t.right(90)
#     t.forward(40)
#     t.right(90)
#
#
#     if height < 0:
#         t.forward(-height)
#     else:
#         t.forward(height)
#
#     t.left(90)
#     t.end_fill()
#     t.forward(10)
#
#
#
# wn = turtle.Screen()
# wn.setup(width=650, height=500)
# wn.title("Color-Coded Turtle Bar Chart with Negative Values")
# wn.bgcolor("lightgreen")
#
# tess = turtle.Turtle()
# tess.color("black")
# tess.pensize(2)
#
#
# xs = [48, 117, -60, 240, -110, 160, 160]
#
# tess.penup()
# tess.pendown()
#
# for v in xs:
#     draw_bar(tess, v)
#
# wn.mainloop()

# import math
# def findHypot(a, b):
#     hypot = (a**2 + b**2) **0.5
#     return hypot
#
# def calcWithMath(a, b):
#     hypot = math.sqrt(a ** 2 + b ** 2)
#     return hypot
#
# print(findHypot(3, 4))
# print(calcWithMath(3, 4))







