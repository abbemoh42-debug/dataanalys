names = []
for i in range(4):
    name = input(f"skriv in namn {i + 1} av 4: ")
    names.append(name)
print("du skrev in:")
for name in names:
  print(name)   

tal = []
for i in range(8):
    sifror = int(input(f"skriv in tal {i + 1} av 8: "))
    tal.append(sifror)
print("du skrev in:")
for sifror in tal:
    print(sifror) 
print("summan:", sum(tal))
sorted_values = sorted(tal)
print("Sorterad lista:", sorted_values)
tal.sort(reverse = True)
print("reversed:",tal)