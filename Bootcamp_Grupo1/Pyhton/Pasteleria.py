# 1. Solicitar la cantidad de pasteles al usuario
cantidad_pasteles = int(input("Ingrese la cantidad de pasteles que desea preparar: "))

# 2. Definir las porciones base para un solo pastel
HUEVOS_BASE = 3
HARINA_BASE = 250
AZUCAR_BASE = 200
MANTEQUILLA_BASE = 150
LECHE_BASE = 200

# 3. Calcular el total multiplicando la base por la cantidad de pasteles
total_huevos = HUEVOS_BASE * cantidad_pasteles
total_harina = HARINA_BASE * cantidad_pasteles
total_azucar = AZUCAR_BASE * cantidad_pasteles
total_mantequilla = MANTEQUILLA_BASE * cantidad_pasteles
total_leche = LECHE_BASE * cantidad_pasteles

# 4. Mostrar los resultados de forma clara y ordenada
print("\n" + "="*35)
print(f" INGREDIENTES PARA {cantidad_pasteles} PASTELES")
print("="*35)
print(f"• Huevos: {total_huevos} unidades")
print(f"• Harina: {total_harina} gramos")
print(f"• Azúcar: {total_azucar} gramos")
print(f"• Mantequilla: {total_mantequilla} gramos")
print(f"• Leche: {total_leche} mililitros")
print("="*35)