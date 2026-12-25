# def divide(a, b):
#     print("Başlıyor")
#
#     if b > 0:
#         result = a / b
#         print("Sonuç:", result)
#
#     elif b < 0:
#         result = a / b
#         print("Sonuç:", result)
#
#     else:
#         print("Sıfıra bölünemez!")
#
#     print("Bitti")
#
#
# divide(10, 4)
# divide(5, 0)




# def readposint():
#     while True:
#         try:
#             number = int(input("Enter a positive integer: "))
#
#             if number > 0:
#                 return number
#             else:
#                 print("Warning! Number must be positive.")
#
#         except ValueError:
#             print("Warning! Please enter a valid integer.")
#
#
# result = readposint()
# print("Your number is:", result)






# def calculate(text):
#     parts = text.split()
#
#     if len(parts) != 3:
#         return "Hatalı ifade"
#     op = parts[1]
#
#     try:
#         a = float(parts[0])
#         b = float(parts[2])
#
#
#     except ValueError:
#         return "Sayı değil"
#
#     op = parts[1]
#
#     if op == "+":
#         return a + b
#
#     elif op == "-":
#         return a - b
#
#     elif op == "*":
#         return a * b
#
#     elif op == "/":
#         if b == 0:
#             return "Sıfıra bölünemez"
#         return a / b
#
#     else:
#         return "Bilinmeyen işlem"
#
#
# while True:
#     text = input("İşlem (çıkmak için q): ")
#
#     if text == "q":
#         break
#
#     result = calculate(text)
#     print(result)




# def process(data, index):
#     try:
#         value = data[index]
#         result = 100 / value
#
#     except IndexError:
#         print("Invalid index")
#
#     except ZeroDivisionError:
#         print("Division by zero")
#
#     else:
#         print("Result:", result)
#
#     finally:
#         print("Process completed")
#
#
# nums = [4, 0, 5]
#
# process(nums, 0)
# process(nums, 1)
# process(nums, 7)




# def totalCost(prices, cart):
#     total = 0
#
#     for item, quantity in cart.items():
#
#         try:
#             quantity = int(quantity)
#             total += prices[item] * quantity
#
#         except ValueError:
#             print("Invalid quantity:", item)
#
#         except KeyError:
#             print("Product not found:", item)
#
#     return total
#
#
# prices = {"elma": 10, "muz": 15, "armut": 20}
# cart = {"elma": "3", "muz": "iki", "kiraz": "2", "armut": "1"}
#
# print("Total cost:", totalCost(prices, cart))





# def withdraw(balance, amount):
#
#     if amount <= 0:
#         raise ValueError("Tutar pozitif olmalı")
#
#     elif amount > balance:
#         raise ValueError("Yetersiz bakiye")
#
#     else:
#         return balance - amount
#
#
# balance = 500
#
# try:
#     amount = float(input("Enter amount: "))
#     balance = withdraw(balance, amount)
#     print("New balance:", balance)
#
# except ValueError as e:
#     print(e)






def c(x):
    print("c başladı")
    result = 10 // x
    print("c bitti")
    return result


# def b(x):
#     print("b başladı")
#     value = c(x)
#     print("b bitti")
#     return value
#
#
# def a(x):
#     try:
#         print("a başladı")
#         v = b(x)
#         print("Sonuç:", v)
#
#     except ZeroDivisionError:
#         print("a hatayı yakaladı")
#
#     print("a bitti")
#
#
# a(2)
# print("---")
# a(0)








