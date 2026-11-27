# def fizz_buzz(n):
#     for i in range(1, n+1):
#         if i % 15 == 0:
#             print("FizzBuzz")
#         elif i % 3 == 0:
#             print("Fizz")
#         elif i % 5 == 0:
#              print("Buzz")
#         else:
#             print(i)
# fizz_buzz(16)


# def digit_sum(n):
#     total = 0
#     while n > 0:
#         total = total + n % 10
#         n = n // 10
#         print(n)
#     return total
# print(digit_sum(1234))


# def alternate_case(s):
#     result = ""
#     for i in range(len(s)):
#         if i % 2 == 0:
#             result += s[i].upper()
#         else:
#             result += s[i].lower()
#     return result
# print(alternate_case("hello world"))



# import turtle
#
# def draw_polygon(t, sides, length):
#     for i in range(sides):
#         t.forward(length)
#         t.left(360 / sides)
#
#
# t = turtle.Turtle()
# t.pensize(3)
#
# shapes = [
#     (3, "red", -150, -30),
#     (4, "yellow", -30, -30),
#     (5, "blue", 90, -30)
# ]
#
# for sides, color, x, y in shapes:
#     t.penup()
#     t.goto(x, y)
#     t.pendown()
#     t.color(color)
#     turtle.bgcolor("lightgreen")
#     draw_polygon(t, sides, 60)
#
# turtle.done()

# import turtle
#
# turtle.bgcolor("lightgreen")
#
# def filled_square(t, size, color):
#     t.fillcolor(color)
#     t.begin_fill()
#
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#
#     t.end_fill()
#
#
# t = turtle.Turtle()
# t.pensize(3)
#
# colors = ["red", "blue", "red", "blue", "red"]
#
# for i in range(5):
#     t.penup()
#     t.goto(-165 + i * 70, -25)
#     t.pendown()
#     filled_square(t, 55, colors[i])
#
# turtle.done()




# import turtle
#
# turtle.bgcolor("lightgreen")
#
# def draw_square(t, size):
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#
# t = turtle.Turtle()
# t.pensize(2)
#
# for i in range(12):
#     draw_square(t, 80)
#     t.left(30)
#
# turtle.done()



# import turtle
#
# turtle.bgcolor("lightgreen")
#
# def draw_square(t, size, fill):
#     if fill:
#         t.fillcolor("black")
#         t.begin_fill()
#
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#
#     if fill:
#         t.end_fill()
#
#
# t = turtle.Turtle()
# t.pensize(2)
#
# for row in range(6):
#     for col in range(6):
#         t.penup()
#         t.goto(-120 + col * 40, -120 + row * 40)
#         t.pendown()
#
#         if (row + col) % 2 == 0:
#             draw_square(t, 40, True)
#         else:
#             draw_square(t, 40, False)
#
# turtle.done()




