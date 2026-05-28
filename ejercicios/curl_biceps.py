from utils.angulos import calcular_angulo

class CurlBiceps:
    def __init__(self):
        self.contador = 0
        self.estado   = "abajo"
        self.feedback = "Colócate de LADO a la cámara"

    def procesar(self, lm):
        hombro = [lm[12].x, lm[12].y]
        codo   = [lm[14].x, lm[14].y]
        muneca = [lm[16].x, lm[16].y]
        angulo = calcular_angulo(hombro, codo, muneca)

        if angulo > 150:
            self.estado = "abajo"
        if angulo < 45 and self.estado == "abajo":
            self.estado = "arriba"
            self.contador += 1
            self.feedback = "¡Rep completa!"

        if angulo > 150:
            self.feedback = "Sube el antebrazo"
        elif angulo < 45:
            self.feedback = "¡Baja controlado!"
        else:
            self.feedback = "Sigue subiendo..."

        return angulo, self.contador, self.feedback
