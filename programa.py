"""Nombre del estudiante: Steven Villegas 
 Curso: Fundamentos de Programación
 Programa: Ingeniería de Sistemas
Código fuente: Autoría propia"""

# Constante
COSTO_KWH = 320.5

# Solicitar consumo al usuario
consumo = float(input("Ingrese consumo mensual en kWh: "))

# Calcular valor base
valor_base = consumo * COSTO_KWH

# Clasificación del consumo
if consumo < 150:
    categoria = "Bajo consumo"
    ajuste = -0.05
    mensaje = "Descuento del 5%"

elif consumo <= 350:
    categoria = "Consumo medio"
    ajuste = 0
    mensaje = "Sin ajuste"

else:
    categoria = "Alto consumo"
    ajuste = 0.12
    mensaje = "Recargo del 12%"

# Calcular valor final
valor_final = valor_base + (valor_base * ajuste)

# Mostrar resultados
print("\n----- RESULTADO DE FACTURACIÓN -----")
print("Categoría:", categoria)
print("Valor base: $", round(valor_base,2))
print("Ajuste aplicado:", mensaje)
print("Total a pagar: $", round(valor_final,2))