from utils.angulos import calcular_angulo

class PressHombros:
    def __init__(self):
        self.contador = 0
        self.estado   = "abajo"
        self.feedback = "Colócate de LADO, codos a 90°"

    def procesar(self, lm):
        codo   = [lm[14].x, lm[14].y]
        hombro = [lm[12].x, lm[12].y]
        cadera = [lm[24].x, lm[24].y]
        angulo = calcular_angulo(codo, hombro, cadera)

        if angulo < 90:
            self.estado = "abajo"
        if angulo > 160 and self.estado == "abajo":
            self.estado = "arriba"
            self.contador += 1
            self.feedback = "¡Brazos extendidos!"

        if angulo < 90:
            self.feedback = "Sube los brazos"
        elif angulo > 160:
            self.feedback = "¡Baja controlado!"
        else:
            self.feedback = "Sigue empujando..."

        return angulo, self.contador, self.feedback
