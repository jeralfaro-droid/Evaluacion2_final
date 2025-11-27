#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Sistema de Rutas - Biblioteca Nacional
Versión con datos simulados para demostración
"""

print("=" * 60)
print("SISTEMA DE RUTAS - BIBLIOTECA NACIONAL")
print("=" * 60)

# Datos de rutas simuladas (Santiago, Chile)
rutas_ejemplo = {
    "ruta1": {
        "distancia": 15.75,
        "tiempo": 25.50,
        "instrucciones": [
            ("Diríjase hacia el norte por Av. Libertador Bernardo O'Higgins", 3.20, 5.10),
            ("Gire a la derecha en Av. Santa Rosa", 2.15, 3.80),
            ("Continue recto durante 5 kilómetros", 5.00, 8.20),
            ("Gire a la izquierda en Av. Vicuña Mackenna", 2.80, 4.50),
            ("Ha llegado a su destino: Biblioteca Nacional", 2.60, 3.90)
        ]
    }
}

while True:
    print("\n")
    origen = input("Ingrese las coordenadas de origen (latitud,longitud)\no escriba 's' o 'salir' para terminar: ")
    
    if origen.lower() in ['s', 'salir']:
        print("\n¡Hasta luego! Gracias por usar el sistema.")
        break
    
    destino = input("Ingrese las coordenadas de destino (latitud,longitud): ")
    
    try:
        # Validar formato de coordenadas
        lat_origen, lon_origen = origen.split(',')
        lat_destino, lon_destino = destino.split(',')
        
        # Convertir a float para validar
        float(lat_origen.strip())
        float(lon_origen.strip())
        float(lat_destino.strip())
        float(lon_destino.strip())
        
        print("\nCalculando ruta...")
        
        # Usar datos simulados
        ruta = rutas_ejemplo["ruta1"]
        distancia_km = ruta["distancia"]
        tiempo_min = ruta["tiempo"]
        
        print("\n" + "=" * 60)
        print("RESULTADO DEL VIAJE")
        print("=" * 60)
        print(f"Distancia total: {distancia_km:.2f} km")
        print(f"Tiempo estimado: {tiempo_min:.2f} minutos")
        
        print("\n--- INSTRUCCIONES PASO A PASO ---")
        for i, (texto, dist, tiempo) in enumerate(ruta["instrucciones"], 1):
            print(f"\n{i}. {texto}")
            print(f"   Distancia: {dist:.2f} km | Tiempo: {tiempo:.2f} min")
        
        print("=" * 60)
    
    except ValueError:
        print("\n❌ Error: Formato de coordenadas inválido.")
        print("Use el formato: latitud,longitud (ejemplo: -33.4489,-70.6693)")
    except Exception as e:
        print(f"\n❌ Error: {e}")

print("\nPrograma finalizado.")
