from utils.angulos import calcular_angulo

class HipThrust:
    def __init__(self):
        self.contador = 0
        self.estado   = "abajo"
        self.feedback = "Colócate de LADO, espalda en suelo"

    def procesar(self, lm):
        hombro = [lm[12].x, lm[12].y]
        cadera = [lm[24].x, lm[24].y]
        rodilla= [lm[26].x, lm[26].y]
        angulo = calcular_angulo(hombro, cadera, rodilla)

        if angulo < 130:
            self.estado = "abajo"
        if angulo > 165 and self.estado == "abajo":
            self.estado = "arriba"
            self.contador += 1
            self.feedback = "¡Aprieta glúteos arriba!"

        if angulo < 130:
            self.feedback = "Sube las caderas"
        elif angulo > 165:
            self.feedback = "¡Baja controlado!"
        else:
            self.feedback = "Casi... sube más"

        return angulo, self.contador, self.feedback
