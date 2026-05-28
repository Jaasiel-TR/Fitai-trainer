from utils.angulos import calcular_angulo

class Triceps:
    def __init__(self):
        self.contador = 0
        self.estado   = "doblado"
        self.feedback = "Colócate de LADO, codo arriba"

    def procesar(self, lm):
        hombro = [lm[12].x, lm[12].y]
        codo   = [lm[14].x, lm[14].y]
        muneca = [lm[16].x, lm[16].y]
        angulo = calcular_angulo(hombro, codo, muneca)

        if angulo < 75:
            self.estado = "doblado"
        if angulo > 155 and self.estado == "doblado":
            self.estado = "extendido"
            self.contador += 1
            self.feedback = "¡Rep!"

        if angulo < 75:
            self.feedback = "Extiende el brazo arriba"
        elif angulo > 155:
            self.feedback = "¡Dobla controlado!"
        else:
            self.feedback = "Sigue extendiendo..."

        return angulo, self.contador, self.feedback
