num1 = float(input("Birinci sayıyı gir: "))
num2 = float(input("İkinci sayıyı gir: "))
print("İşlem seç: +, -, *, /")
operation = input("İşlem: ")
if operation == "+":
  print("Sonuç:", num1 + num2)
elif operation == "-":
  print("Sonuç:", num1 - num2)
elif operation == "*":
  print("Sonuç:", num1 * num2)
elif operation == "/":
  if num2 == 0:
    print("Sıfıra bölme hatası")
else:
  print("Sonuç:", num1 / num2)
  


