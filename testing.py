count = 0
for number in range(1, 10):
  if number % 2 == 0:
     count += 1
     print(number)

print(f"We have {count} even numbers")

count2 = 0
for odd in range(1, 10):
    if odd % 2 != 0:
       count2 += 1
       print(odd)
print(f"We have {count2} odd numbers")

def salutation(name, surname):
    print(f"Hi {name} {surname}")

salutation(name = "John",surname= "Smith")