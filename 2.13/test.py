# a = int(input("a too oruul: "))
# b = float(input("b butarhai too oruul: "))

# c = a + b
# print(c)

# int - buhel too
# float - butarhai too
# str - text usgen utga, string
# bool - true , false

# list - [] olon shirheg
# list(str) = [zovhon texten utguud]
# list(int) = [zovhon texten utguud]

# array, hashmap, {} - {"name": "Byambaa", "age": 35, "female": False}

# a = 5
# b = 3.5
# c = 'hello'
# d = True

# print(a,b,c,d)

print("-" * 80)
print("1. Hurdatgal oloh")
print("2. Mass oloh")
print("3. Energy oloh")
print("-" * 80)

choice = int(input("Songoltiinhoo toog oruulna uu: "))

if choice == 1:
    m = float(input("jin oruul: "))
    F = float(input('Energy oruul: '))
    a = F/m
    print("Tanii hurdatgal: ", a)
elif choice == 2:
    a = float(input("hurdatgal oruul: "))
    F = float(input('Energy oruul: '))
    m = F/a
    print("Tanii mass: ", m)
else:
    a = float(input("hurdatgal oruul: "))
    m = float(input("jin oruul: "))
    F = m*a
    pritn("Tanii Energy: ", F)

# a = float(input('Hurdatgal oruul: '))

# F = m*a
# print(f"E = {F}")