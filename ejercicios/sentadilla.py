from utils.angulos import calcular_angulo

class Sentadilla:
    def __init__(self):
        self.contador = 0
        self.estado   = "arriba"
        self.feedback = "Colócate de LADO a la cámara"

    def procesar(self, lm):
        cadera  = [lm[24].x, lm[24].y]
        rodilla = [lm[26].x, lm[26].y]
        tobillo = [lm[28].x, lm[28].y]
        angulo = calcular_angulo(cadera, rodilla, tobillo)

        if angulo > 160:
            self.estado = "arriba"
        if angulo < 90 and self.estado == "arriba":
            self.estado = "abajo"
            self.contador += 1
            self.feedback = "¡Buena rep! Sube"

        if self.estado == "arriba":
            self.feedback = "Baja las caderas..."
        elif angulo < 90:
            self.feedback = "¡Perfecto! Sube"
        elif angulo < 130:
            self.feedback = "Baja un poco más"

        return angulo, self.contador, self.feedback
