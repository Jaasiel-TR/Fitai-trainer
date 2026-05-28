import time
from utils.angulos import calcular_angulo

class Plancha:
    def __init__(self):
        self.contador = 0
        self.estado   = "fuera"
        self.feedback = "Colócate de LADO en posición plancha"
        self._inicio  = None

    def procesar(self, lm):
        hombro = [lm[12].x, lm[12].y]
        cadera = [lm[24].x, lm[24].y]
        tobillo= [lm[28].x, lm[28].y]
        angulo = calcular_angulo(hombro, cadera, tobillo)

        if angulo > 155:
            if self._inicio is None:
                self._inicio = time.time()
            self.contador = int(time.time() - self._inicio)
            self.feedback = f"¡Aguanta! {self.contador}s"
            self.estado   = "en_plancha"
        else:
            self._inicio = None
            self.estado  = "fuera"
            if angulo < 155:
                self.feedback = "Cadera muy baja — súbela"

        return angulo, self.contador, self.feedback
