from utils.angulos import calcular_angulo

class Abdomen:
    def __init__(self):
        self.contador = 0
        self.estado   = "abajo"
        self.feedback = "Acuéstate, colócate de LADO a la cámara"

    def procesar(self, lm):
        hombro = [lm[12].x, lm[12].y]
        cadera = [lm[24].x, lm[24].y]
        rodilla= [lm[26].x, lm[26].y]
        angulo = calcular_angulo(hombro, cadera, rodilla)

        if angulo > 130:
            self.estado = "abajo"
        if angulo < 80 and self.estado == "abajo":
            self.estado = "arriba"
            self.contador += 1
            self.feedback = "¡Rep! Baja despacio"

        if angulo > 130:
            self.feedback = "Sube el torso"
        elif angulo < 80:
            self.feedback = "¡Baja controlado!"
        else:
            self.feedback = "Aprieta el abdomen"

        return angulo, self.contador, self.feedback
