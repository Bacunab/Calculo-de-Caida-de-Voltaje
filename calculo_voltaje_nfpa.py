import math

# Tabla 310.16 (75 °C, tres conductores en canalización, ambiente 30 °C)
tabla_310_16 = {
    "cobre": {
        14: 20, 12: 25, 10: 35, 8: 50, 6: 65, 4: 85,
        2: 115, 0: 150, 2/0: 175, 3/0: 200, 4/0: 230,
        250: 290, 350: 350, 500: 430, 600: 475, 750: 535
    },
    "aluminio": {
        12: 20, 10: 30, 8: 40, 6: 50, 4: 65,
        2: 90, 0: 120, 2/0: 135, 3/0: 155, 4/0: 180,
        250: 215, 350: 270, 500: 340, 600: 385, 750: 435
    }
}

def caida_voltaje(longitud, corriente, resistencia, tension, fases=1):
    """Calcula la caída de voltaje en un conductor."""
    if fases == 1:
        caida = 2 * longitud * corriente * resistencia
    elif fases == 3:
        caida = math.sqrt(3) * longitud * corriente * resistencia
    else:
        raise ValueError("Número de fases inválido")

    porcentaje = (caida / tension) * 100
    return caida, porcentaje

def validar_nfpa(material, calibre, corriente, porcentaje):
    """Valida ampacidad y caída de voltaje según NFPA 70."""
    ampacidad = tabla_310_16[material][calibre]
    cumple_ampacidad = corriente <= ampacidad
    cumple_3 = porcentaje <= 3   # Circuito derivado
    cumple_5 = porcentaje <= 5   # Alimentador + derivado
    return cumple_ampacidad, cumple_3, cumple_5

# Ejemplo de uso
if __name__ == "__main__":
    resistencia_cobre = 0.0172 / 1000  # ohm/m
    caida, porcentaje = caida_voltaje(50, 20, resistencia_cobre, 220, fases=1)
    cumple_amp, cumple_3, cumple_5 = validar_nfpa("cobre", 12, 20, porcentaje)

    print(f"Caída: {caida:.4f} V ({porcentaje:.2f}%)")
    print("Cumple ampacidad:", cumple_amp)
    print("Cumple límite 3%:", cumple_3)
    print("Cumple límite 5%:", cumple_5)
