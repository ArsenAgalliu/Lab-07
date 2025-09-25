
a = float(input("Jep a: "))
b = float(input("Jep b: "))

shuma = round(a + b, 2)
diferenca = round(a - b, 2)
produkti = round(a * b, 2)

if b != 0:
    pjesetimi = round(a / b, 2)
    pjesetimi_i_plote = int(a // b)
    mbetja = round(a % b, 2)
else:
    pjesetimi = "Nuk mund të pjesëtohet me zero!"
    pjesetimi_i_plote = "Nuk mund të llogaritet // me zero!"
    mbetja = "Nuk ka mbetje kur pjesëtohet me zero!"

fuqi_a = round(a ** 2, 2)
fuqi_b = round(b ** 3, 2)

print("Shuma:", shuma)
print("Diferenca:", diferenca)
print("Produkti:", produkti)
print("Pjesetimi:", pjesetimi)
print("Pjesetimi_i_plote:", pjesetimi_i_plote)
print("Mbetja:", mbetja)
print("Fuqi a^2:", fuqi_a)
print("Fuqi b^3:", fuqi_b)
