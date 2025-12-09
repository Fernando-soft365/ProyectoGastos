import csv
from datetime import datetime
import os
import string


ARCHIVO = 'gastos.csv'  # Lo ponemos en Mayusculas porque es una constante

def añadir_gasto():
    print('\n---NUEVO GASTO---')
    concepto = input('Elija un concepto(ej: Café): ')
    while True:
        entrada = input('Establezca la cantidad: ')
        
        try:
            monto = float(entrada)
            if monto <= 0.0:
                print('Elija un numero valido:')
            else:
                break
        except ValueError:
            print('Elija un numero valido(Ej: 8) ')
            
    fecha_actual  = datetime.strftime(datetime.now(), '%d-%m-%Y')
    
    linea = f'{concepto},{monto},{fecha_actual}'
    
    
    with open(ARCHIVO, 'a') as f:
        f.write(f'{linea}\n')
    
    print('GUARDADO✅')

def ver_gastos():
    print('\n--- 👁️ SUS GASTOS ---')
    
    # Usamos 'try' por si el archivo aún no existe (primera vez que ejecutas)
    try:
        with open(ARCHIVO, 'r') as f:
            lector = csv.reader(f)
            
            print(f"{'FECHA':<12} | {'CONCEPTO':<15} | {'MONTO'}")
            print("-" * 40)
            cont = 0
            # Aquí viene la magia
            for linea in lector:
                # Blindaje: Si hay una línea vacía al final, la saltamos
                if not linea: 
                    continue
                
                # Desempaquetamos de forma segura
                concepto, monto, fecha = linea
                cont += float(monto)
                # Imprimimos bonito usando las variables directas
                # El :<12 significa "ocupa 12 espacios a la izquierda" (alineación)
                print(f"{fecha:<12} | {concepto:<15} | {monto}€")
            # :.2f significa "Formato Float con 2 decimales"
            print(f'💰 TOTAL GASTADO: {cont:.2f}€')    
    except FileNotFoundError:
        print("📭 Aún no tienes gastos guardados.")
    except ValueError:
        print("⚠️ Error: El archivo tiene un formato extraño (líneas vacías o mal escritas).")
            
            
        



def menu(): #Definimos el menu que le vamos a mostrar al runnear el codigo
    
    while True:
        print('\n1. Añadir gasto')
        print('2. Ver gastos')
        print('3. Salir')
        
        option = input('Elija una opcion: ')
        
        if option == '1':
            añadir_gasto()
        elif option == '2':
            ver_gastos()
        elif option == '3':
            print('Has pronto! 👋')
            break
        else:
            print('Elija una opcion valida')


if __name__ == '__main__':
    menu()