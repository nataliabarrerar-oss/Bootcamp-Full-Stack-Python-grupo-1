# Declaro e inicializo la variable Hora
Hora = int(input("Tiempo en horas: "))

# Declaro e inicializo la variable Minutos
Minutos = int(input("Tiempo en Minutos: "))

# Declaro e inicializo la variable Segundos
Segundos = int(input("Tiempo en Segundos: "))

# Realizo la operación para convertir a segundos
Total = (Hora*3600 + Minutos*60 + Segundos) 

# Muestro el resultado 
print("Total Segundos es:", Total)