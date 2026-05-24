from django.shortcuts import render
import math

# 1. FORMULARIO ORIGINAL
def index(request):
    context = {
        'titulo': "Formulario de Encuesta"
    }
    return render(request, 'encuesta/formulario.html', context)

def enviar(request):
    nom = request.POST['nombre']
    correo = request.POST['email']
    return render(request, 'encuesta/respuesta.html', {
        'nombre': f"Bienvenido: {nom}",
        'email': correo
    })

# 2. TAREA: CALCULADORA
def calculadora(request):
    return render(request, 'encuesta/calculadora.html')

def resultado_cal(request):
    n1 = int(request.POST['num1'])
    n2 = int(request.POST['num2'])
    op = request.POST['operacion']
    if op == 'suma':
        res = n1 + n2
        txt = f"La suma de {n1} + {n2} = {res}"
    elif op == 'resta':
        res = n1 - n2
        txt = f"La resta de {n1} - {n2} = {res}"
    else:
        res = n1 * n2
        txt = f"La multiplicación de {n1} * {n2} = {res}"
    return render(request, 'encuesta/respuesta.html', {'nombre': txt})

# 3. TAREA: CILINDRO
def cilindro(request):
    return render(request, 'encuesta/cilindro.html')

def resultado_cil(request):
    h = float(request.POST['altura'])
    d = float(request.POST['diametro'])
    volumen = math.pi * ((d/2)**2) * h
    txt = f"El volumen del cilindro es: {volumen:.2f} m3"
    return render(request, 'encuesta/respuesta.html', {'nombre': txt})
