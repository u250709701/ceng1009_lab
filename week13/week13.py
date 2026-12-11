# sentence = input("Please enter a sentence: ")
#
# sentence = sentence.lower()
#
# for letter in "abcdefghijklmnopqrstuvwxyz":
#     count = sentence.count(letter)
#
#     if count > 0:
#         print(letter, count)





# ages = {"ayşe":20, "can":19, "zeynep":21}
#
# empty  ={}
# print(ages)
# print(len(ages))
# print(ages["ayşe"])
#
# for key in ages.kyes():
#     print(key)
#  for value in ages.values():
#     print(value)
# for item in ages.items():
#     print(item)


# def translator(sentence):
#     pirate = {
#         "sir": "matey",
#         "hotel": "fleabag inn",
#         "student": "swabbie",
#         "boy": "matey",
#         "madam": "proud beauty",
#         "professor": "foul blaggart",
#         "hello": "avast",
#         "students": "swabbies"
#     }
#
#     words = sentence.split()
#     result = []
#
#     for word in words:
#         if word in pirate:
#             result.append(pirate[word])
#         else:
#             result.append(word)
#
#     return " ".join(result)
#
#
# print(translator("hello there students"))


# grades = {
#     "Ayşe": [85, 92, 78],
#     "Mehmet": [55, 61, 48],
#     "Zeynep": [90, 88, 95],
#     "Can": [70, 65, 80]
# }


# a) Calculate average
# def average(scores):
#     total = 0
#
#     for score in scores:
#         total += score
#
#     return total / len(scores)


# Get letter grade
# def getGrade(mark):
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


# b) Print report card
# def reportCard(grades):
#     for name in grades:
#         avg = average(grades[name])
#         grade = getGrade(avg)
#
#         print(name, round(avg, 1), grade)


# c) Find top student
# def topStudent(grades):
#     top_name = ""
#     highest = 0
#
#     for name in grades:
#         avg = average(grades[name])
#
#         if avg > highest:
#             highest = avg
#             top_name = name
#
#     return top_name
#
#
# # Test
# reportCard(grades)
#
# print(topStudent(grades))






# def wordCount(text):
#     text = text.lower()
#     words = text.split()
#
#     counts = {}
#
#     for word in words:
#         if word in counts:
#             counts[word] += 1
#         else:
#             counts[word] = 1
#
#     return counts
#
#
# def mostCommon(counts):
#     most_word = ""
#     highest = 0
#
#     for word in counts:
#         if counts[word] > highest:
#             highest = counts[word]
#             most_word = word
#
#     return most_word
#
#
# def palindromeWords(counts):
#     result = []
#
#     for word in counts:
#         if len(word) >= 2 and word == word[::-1]:
#             result.append(word)
#
#     return result
#
#
# text = "Anna ve Ali kayak yaptı ve Anna çok güldü ve kayak bitti"
#
# counts = wordCount(text)
#
# print(counts)
# print("Most common:", mostCommon(counts))
# print("Palindromes:", palindromeWords(counts))