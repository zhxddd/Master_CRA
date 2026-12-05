import inspect
import csv
from sistemas import biotem
import motor_difuso

print('\nBU02:', [biotem(42.75, 971, v) for v in (1, 2, 3)])
print('Ejemplo polar:', [biotem(80, 500, v) for v in (1, 2)])
maximo = -1.0
casos = []
with open('comparacion_bases_mamdani.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['latitud', 'altitud', 'canonica', 'no_canonica', 'diferencia_absoluta'])
    for i in range(361): #for de latitud
        lat = i / 4
        for alt in range(0, 6001, 50): #for de altitud
            a, b = biotem(lat, alt, 1), biotem(lat, alt, 2)
            d = abs(a-b) #mamdani error v1 and v2
            w.writerow([lat, alt, a, b, d])
            if d > maximo: #si la diferencia es mayor que el maximo, se actualiza el maximo y se guarda el caso para ver si v1 y v2 difieren
                maximo = d
                casos = [(lat, alt, a, b)]
            elif d == maximo:
                casos.append((lat, alt, a, b))
        if i % 40 == 0:
            print(f'Latitud {lat}° procesada', flush=True)
print('Diferencia máxima:', maximo)
print('Casos máximos (lat, alt, canónica, no canónica):', casos)
