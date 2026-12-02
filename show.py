def get_temperatures(temperatures):
    temperatures = []
    for i in range(4):
        temperature = int(input(f"skriv in temperatur {i + 1} av 4: "))
        temperatures.append(temperature)
    
    print("Du skrev in:")
    for temperature in temperatures:
        print(temperature)
    return temperatures

   
