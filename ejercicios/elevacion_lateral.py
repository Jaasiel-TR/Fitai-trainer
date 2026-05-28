from utils.angulos import calcular_angulo

class ElevacionLateral:
    def __init__(self):
        self.contador = 0
        self.estado   = "abajo"
        self.feedback = "Colócate de FRENTE, brazos abajo"

    def procesar(self, lm):
        muneca = [lm[16].x, lm[16].y]
        hombro = [lm[12].x, lm[12].y]
        cadera = [lm[24].x, lm[24].y]
        angulo = calcular_angulo(muneca, hombro, cadera)

        if angulo < 30:
            self.estado = "abajo"
        if angulo > 80 and self.estado == "abajo":
            self.estado = "arriba"
            self.contador += 1
            self.feedback = "¡Buena elevación!"

        if angulo < 30:
            self.feedback = "Levanta brazos al lado"
        elif angulo > 80:
            self.feedback = "¡Baja controlado!"
        else:
            self.feedback = "Llega a la altura del hombro"

        return angulo, self.contador, self.feedback
