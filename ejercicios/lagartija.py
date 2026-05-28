from utils.angulos import calcular_angulo

class Lagartija:
    def __init__(self):
        self.contador = 0
        self.estado   = "arriba"
        self.feedback = "Colócate de LADO en posición plancha"

    def procesar(self, lm):
        hombro = [lm[12].x, lm[12].y]
        codo   = [lm[14].x, lm[14].y]
        muneca = [lm[16].x, lm[16].y]
        angulo = calcular_angulo(hombro, codo, muneca)

        if angulo > 155:
            self.estado = "arriba"
        if angulo < 85 and self.estado == "arriba":
            self.estado = "abajo"
            self.contador += 1
            self.feedback = "¡Rep! Sube"

        if angulo > 155:
            self.feedback = "Baja el pecho al suelo"
        elif angulo < 85:
            self.feedback = "¡Empuja hacia arriba!"
        else:
            self.feedback = "Cuerpo recto como tabla"

        return angulo, self.contador, self.feedback
