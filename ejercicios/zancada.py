from utils.angulos import calcular_angulo

class Zancada:
    def __init__(self):
        self.contador = 0
        self.estado   = "arriba"
        self.feedback = "Colócate de LADO, da un paso al frente"

    def procesar(self, lm):
        cadera  = [lm[24].x, lm[24].y]
        rodilla = [lm[26].x, lm[26].y]
        tobillo = [lm[28].x, lm[28].y]
        angulo = calcular_angulo(cadera, rodilla, tobillo)

        if angulo > 160:
            self.estado = "arriba"
        if angulo < 95 and self.estado == "arriba":
            self.estado = "abajo"
            self.contador += 1
            self.feedback = "¡Rep! Cambia pierna"

        if angulo > 160:
            self.feedback = "Da el paso y baja"
        elif angulo < 95:
            self.feedback = "¡Sube! Rodilla a 90°"
        else:
            self.feedback = "Baja un poco más..."

        return angulo, self.contador, self.feedback
