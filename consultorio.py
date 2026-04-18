tipos_cliente = {"1": "Particular", "2": "EPS", "3": "Prepagada"}
tipos_atencion = {"1": "Limpieza", "2": "Calzas", "3": "Extracción", "4": "Diagnóstico"}

clientes = []

def formato_cop(valor):
    return "$" + format(valor, ",").replace(",", ".")

while True:
    print("\n--- NUEVO CLIENTE ---")
    
    cedula = input("Cédula: ")
    nombre = input("Nombre: ")
    telefono = input("Teléfono: ")

    print("Tipo de cliente: 1.Particular 2.EPS 3.Prepagada")
    tipo_cliente = input("Seleccione: ")
    
    print("Tipo de atención: 1.Limpieza 2.Calzas 3.Extracción 4.Diagnóstico")
    tipo_atencion = input("Seleccione: ")
    
    print("Prioridad: 1.Normal 2.Urgente")
    prioridad = input("Seleccione: ")
    
    if tipo_atencion == "1" or tipo_atencion == "4":
        cantidad = 1
    else:
        cantidad = int(input("Cantidad: "))
        
    if tipo_cliente == "1":
        valor_cita = 80000
    elif tipo_cliente == "2":
        valor_cita = 5000
    else:
        valor_cita = 30000
        
    if tipo_cliente == "1": 
        if tipo_atencion == "1":
            valor_atencion = 60000
        elif tipo_atencion == "2":
            valor_atencion = 80000
        elif tipo_atencion == "3":
            valor_atencion = 100000
        else:
            valor_atencion = 50000

    elif tipo_cliente == "2": 
        if tipo_atencion == "1":
            valor_atencion = 0
        elif tipo_atencion == "2":
            valor_atencion = 40000
        elif tipo_atencion == "3":
            valor_atencion = 40000
        else:
            valor_atencion = 0

    else:  
        if tipo_atencion == "1":
            valor_atencion = 0
        elif tipo_atencion == "2":
            valor_atencion = 10000
        elif tipo_atencion == "3":
            valor_atencion = 10000
        else:
            valor_atencion = 0
            

    total = valor_cita + (valor_atencion * cantidad)
    
    if prioridad == "2":
        total = int(total * 1.2)
    
    print("Total a pagar:", formato_cop(total))
    
    cliente = {
        "cedula": cedula,
        "nombre": nombre,
        "total": total,
        "tipo_atencion": tipos_atencion[tipo_atencion],
        "tipo_cliente": tipos_cliente[tipo_cliente]
    }

    clientes.append(cliente)
    
    continuar = input("¿Agregar otro cliente? (s/n): ")
    if continuar.lower() != "s":
        break
    
print("\n--- RESULTADOS ---")

print("Total clientes:", len(clientes))

ingresos = sum(c["total"] for c in clientes)
print("Ingresos totales:", formato_cop(ingresos))

extracciones = sum(1 for c in clientes if c["tipo_atencion"] == "Extracción")
print("Clientes con extracción:", extracciones)

clientes.sort(key=lambda x: x["total"], reverse=True)

print("\n--- CLIENTES ORDENADOS ---")
for c in clientes:
    print(f"{c['cedula']} - {c['nombre']} - {c['tipo_cliente']} - {c['tipo_atencion']} - {formato_cop(c['total'])}")
    
    
buscar = input("\nIngrese cédula a buscar: ")

for c in clientes:
    if c["cedula"] == buscar:
        print("\n--- CLIENTE ENCONTRADO ---")
        print("Cédula:", c["cedula"])
        print("Nombre:", c["nombre"])
        print("Tipo cliente:", c["tipo_cliente"])
        print("Tipo atención:", c["tipo_atencion"])
        print("Total:", formato_cop(c["total"]))
        break
else:
    print("No encontrado")