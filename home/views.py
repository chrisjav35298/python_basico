from django.shortcuts import render



personas = [
    {"nombre": "Ana", "edad": 23, "ciudad": "Resistencia", "salario": 800000, "dni": 123456},
    {"nombre": "Luis", "edad": 35, "ciudad": "Corrientes", "salario": 750000, "dni": 123457},
    {"nombre": "Carlos", "edad": 40, "ciudad": "Santa Fe", "salario": 900000, "dni": 123458},
    {"nombre": "María", "edad": 29, "ciudad": "Córdoba", "salario": 950000, "dni": 123459},
    {"nombre": "Pedro", "edad": 45, "ciudad": "Santa Fe", "salario": 880000, "dni": 123454},
]

def personas_por_ciudad(personas, ciudad):
    resultado = []
    for persona in personas:
        if persona["ciudad"] == ciudad:
            resultado.append(persona)
    return resultado


def persona_con_su_detalle(personas, nro_dni):
    for persona in personas:
        if persona["dni"] == nro_dni:
            return persona
    return None


def personas_por_edad(personas, edad):
    resultado = []
    for persona in personas:
        if persona['edad'] >= edad:
            resultado.append(persona)
    return resultado

def personas_por_salario(personas):
    ordenadas = sorted(personas, key=lambda p: p["salario"], reverse=True)
    return ordenadas


def persona_detalle(personas,dni):
    for persona in personas:
        if  persona['dni'] == dni:
            return persona


# def index(request):
#     return render(request, "home/index.html", {
#         "personas": personas,
#         "ciudad": "Todas"
#     })
def index(request):
    ciudades = list({p["ciudad"] for p in personas})  # ciudades únicas
    dnis = list({p["dni"] for p in personas})  # dni

    return render(request, "home/index.html", {
        "ciudades": ciudades,
        "dnis":dnis
    })

def personas_ciudad(request, nombre_ciudad):
    filtradas = personas_por_ciudad(personas, nombre_ciudad)
    salarios = [p["salario"] for p in filtradas]
    promedio = round(sum(salarios) / len(salarios))

    return render(request, "home/personas_ciudad.html", {
        "personas": filtradas, "ciudad": nombre_ciudad, "promedio":promedio 
    })
    
def personas_detalle(request, nro_dni):
    filtradas = persona_con_su_detalle(personas, nro_dni)

    return render(request, "home/personas_detalle.html", {
        "personas": filtradas, "ciudad": nro_dni, 
    })
   
   
   
    
def personas_mayores_de_cierta_edad(request, edad):
    filtradas = personas_por_edad(personas, edad)
    return render(request, "home/personas_por_edad.html", {
        "personas":filtradas, "edad":edad
    })
    

def personas_orden_salarial(request):
    filtradas = personas_por_salario(personas)
    return render(request, "home/personas_orden_salarial.html", {
        "personas": filtradas
    })
    
    
def personas_con_detalles(request, nro_dni):
    filtradas = persona_detalle(personas, nro_dni)

    return render(request, "home/personas_detalle.html", {
        "personas": filtradas, 
    })