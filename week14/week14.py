# infile = open ("studentdata.txt", "r")
# for line in infile:
#     valuse = line.split()
#     name = valuse[0]
#
#     scores = []
#     for item in valuse[1:]:
#         scores.append(int(item))
#     total = sum(scores)
#     avg = total / len(scores)
#
#
#     print(name, "min", min(scores) ,"max",  max(scores) ,"avg", avg)
# infile.close()


# import turtle
#
#
# screen = turtle.Screen()
# screen.title("Mystery Drawing")
# screen.setup(width=1000, height=700)
#
#
# t = turtle.Turtle()
# t.speed(0)
# t.pensize(2)
#
#
# with open("mystery.txt", "r") as file:
#     for line in file:
#         line = line.strip()
#
#         if line == "UP":
#             t.penup()
#
#         elif line == "DOWN":
#             t.pendown()
#
#         elif line:
#             x, y = map(int, line.split())
#             t.goto(x, y)
#
#
# t.hideturtle()
# turtle.done()




# outfile = open("numbers.txt", "w")
#
# for i in range(5):
#     num = input("Enter a number: " + str(i + 1) + ":")
#     outfile.write(num + "\n")
#
# outfile.close()
# infile = open("numbers.txt", "r")
#
# total = 0
#
# for line in infile:
#     total = total +int(line)
#
# infile.close()
#
# print("The sum is:", total)




# infile = open("python_text.txt", "r")
#
# count = 0
#
# for line in infile:
#     words = line.split()
#     for word in words:
#         if word.strip(".,!?()") == "Python":
#             count += 1
#
# infile.close()
#
# print("Python appears", count, "times")



# infile = open("students.txt", "r")
#
# students = []
#
# for line in infile:
#     students.append(line.strip())
#
# infile.close()
#
# students.sort()
#
# outfile = open("sorted_students.txt", "w")
#
# for name in students:
#     outfile.write(name + "\n")
#
# outfile.close()
#
# print("Names sorted successfully!")




# def remove_blank_lines(source, destination):
#     infile = open(source, "r")
#     outfile = open(destination, "w")
#
#     for line in infile:
#         if line.strip():
#             outfile.write(line)
#
#     infile.close()
#     outfile.close()
#
#
# remove_blank_lines("messy.txt", "clean.txt")




# def filter_even(filename):
#     infile = open(filename, "r")
#
#     for line in infile:
#         numbers = line.split()
#         for num in numbers:
#             if int(num) % 2 == 0:
#                 print(num)
#
#     infile.close()
#
#
# filter_even("numbers.txt")





