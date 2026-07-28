salario_bruto = float (input("salario bruto: "))
porcentaje = float (input("% Impuestos: "))
deducciones = float (input("deducciones: "))
impuestos = salario_bruto * (porcentaje /100)
salario_neto = salario_bruto - impuestos - deducciones
print("Salario neto:", salario_neto)