from utils.angulos import calcular_angulo

class PesoMuerto:
    def __init__(self):
        self.contador = 0
        self.estado   = "arriba"
        self.feedback = "Colócate de LADO, pies al ancho de hombros"

    def procesar(self, lm):
        hombro = [lm[12].x, lm[12].y]
        cadera = [lm[24].x, lm[24].y]
        rodilla= [lm[26].x, lm[26].y]
        angulo = calcular_angulo(hombro, cadera, rodilla)

        if angulo > 160:
            self.estado = "arriba"
        if angulo < 70 and self.estado == "arriba":
            self.estado = "abajo"
            self.contador += 1
            self.feedback = "¡Rep! Sube con glúteos"

        if angulo > 160:
            self.feedback = "Inclínate hacia adelante"
        elif angulo < 70:
            self.feedback = "¡Sube! Activa glúteos"
        else:
            self.feedback = "Espalda SIEMPRE recta"

        return angulo, self.contador, self.feedback
