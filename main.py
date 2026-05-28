import cv2
import mediapipe as mp

from ejercicios.sentadilla        import Sentadilla
from ejercicios.curl_biceps       import CurlBiceps
from ejercicios.lagartija         import Lagartija
from ejercicios.press_hombros     import PressHombros
from ejercicios.elevacion_lateral import ElevacionLateral
from ejercicios.triceps           import Triceps
from ejercicios.zancada           import Zancada
from ejercicios.peso_muerto       import PesoMuerto
from ejercicios.abdomen           import Abdomen
from ejercicios.plancha           import Plancha
from ejercicios.hip_thrust        import HipThrust

from mediapipe.tasks import python as mp_python
from mediapipe.tasks.python.vision import PoseLandmarker, PoseLandmarkerOptions, RunningMode
import urllib.request
import os

MODEL_PATH = "pose_landmarker_full.task"
MODEL_URL  = "https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_full/float16/latest/pose_landmarker_full.task"

if not os.path.exists(MODEL_PATH):
    print("Descargando modelo... (solo la primera vez)")
    urllib.request.urlretrieve(MODEL_URL, MODEL_PATH)
    print("Modelo descargado.")

VERDE    = (0, 220, 90)
BLANCO   = (255, 255, 255)
ROJO     = (0, 60, 220)
GRIS     = (25, 25, 25)
AMARILLO = (0, 210, 255)

EJERCICIOS = {
    '1': ('Sentadilla',        Sentadilla(),        'Cuadriceps / Gluteos'),
    '2': ('Curl Biceps',       CurlBiceps(),        'Biceps'),
    '3': ('Lagartija',         Lagartija(),         'Pecho / Triceps'),
    '4': ('Press Hombros',     PressHombros(),      'Deltoides'),
    '5': ('Elevacion Lateral', ElevacionLateral(),  'Hombro Lateral'),
    '6': ('Triceps',           Triceps(),           'Triceps'),
    '7': ('Zancada',           Zancada(),           'Gluteos / Cuad.'),
    '8': ('Peso Muerto',       PesoMuerto(),        'Isquiotibiales'),
    '9': ('Abdominales',       Abdomen(),           'Core / Abdomen'),
    '0': ('Plancha (seg)',      Plancha(),           'Core Isometrico'),
    'h': ('Hip Thrust',        HipThrust(),         'Gluteos'),
}

ejercicio_key = '1'

CONEXIONES = [
    (11,13),(13,15),(12,14),(14,16),
    (11,12),(23,24),(11,23),(12,24),
    (23,25),(25,27),(24,26),(26,28),
    (27,29),(28,30),(29,31),(30,32)
]

def dibujar_esqueleto(frame, landmarks):
    h, w = frame.shape[:2]
    for a, b in CONEXIONES:
        if a < len(landmarks) and b < len(landmarks):
            cv2.line(frame,
                     (int(landmarks[a].x*w), int(landmarks[a].y*h)),
                     (int(landmarks[b].x*w), int(landmarks[b].y*h)),
                     BLANCO, 2)
    for lm in landmarks:
        cv2.circle(frame, (int(lm.x*w), int(lm.y*h)), 4, VERDE, -1)

def barra_superior(frame, nombre, musculo):
    cv2.rectangle(frame, (0,0), (frame.shape[1], 58), GRIS, -1)
    cv2.putText(frame, f'FitAI  |  {nombre}',
                (10,32), cv2.FONT_HERSHEY_SIMPLEX, 0.80, VERDE, 2)
    cv2.putText(frame, f'Musculo: {musculo}',
                (10,52), cv2.FONT_HERSHEY_SIMPLEX, 0.38, (140,140,140), 1)
    cv2.putText(frame, 'Q=Salir  R=Reset  F=Pantalla',
                (frame.shape[1]-260, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.38, (100,100,100), 1)

def menu_ejercicios(frame, activa):
    h, w = frame.shape[:2]
    cv2.rectangle(frame, (0,58), (w,112), (15,15,15), -1)
    teclas    = list(EJERCICIOS.keys())
    ancho_col = w // len(teclas)
    for i, k in enumerate(teclas):
        color = VERDE if k == activa else (90,90,90)
        x = 6 + i * ancho_col
        cv2.putText(frame, f'[{k}]', (x,78),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.35, color, 1)
        cv2.putText(frame, EJERCICIOS[k][0][:9], (x,98),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.33, color, 1)

def barra_inferior(frame, contador, angulo, feedback, unidad='reps'):
    h, w = frame.shape[:2]
    cv2.rectangle(frame, (0,h-80), (w,h), GRIS, -1)
    etiqueta = 'REPS' if unidad == 'reps' else 'SEG'
    cv2.putText(frame, etiqueta, (15,h-55),
                cv2.FONT_HERSHEY_SIMPLEX, 0.50, VERDE, 1)
    cv2.putText(frame, str(contador), (15,h-12),
                cv2.FONT_HERSHEY_SIMPLEX, 1.70, BLANCO, 3)
    cx = w // 2
    cv2.putText(frame, 'ANGULO', (cx-55,h-55),
                cv2.FONT_HERSHEY_SIMPLEX, 0.50, VERDE, 1)
    cv2.putText(frame, f'{angulo:.0f} deg', (cx-55,h-12),
                cv2.FONT_HERSHEY_SIMPLEX, 0.90, BLANCO, 2)
    cv2.putText(frame, feedback, (cx+70,h-28),
                cv2.FONT_HERSHEY_SIMPLEX, 0.60, AMARILLO, 2)

def main():
    global ejercicio_key

    options = PoseLandmarkerOptions(
        base_options=mp_python.BaseOptions(model_asset_path=MODEL_PATH),
        running_mode=RunningMode.VIDEO,
        num_poses=1,
        min_pose_detection_confidence=0.5,
        min_pose_presence_confidence=0.5,
        min_tracking_confidence=0.5,
    )

    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
    if not cap.isOpened():
        print("ERROR: No se pudo abrir la cámara.")
        return

    cv2.namedWindow('FitAI Trainer', cv2.WINDOW_NORMAL)
    cv2.setWindowProperty('FitAI Trainer', cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)

    timestamp_ms = 0
    fullscreen   = True

    with PoseLandmarker.create_from_options(options) as landmarker:
        while True:
            ok, frame = cap.read()
            if not ok:
                break

            frame    = cv2.flip(frame, 1)
            rgb      = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)

            timestamp_ms += 33
            resultado = landmarker.detect_for_video(mp_image, timestamp_ms)

            nombre, obj, musculo = EJERCICIOS[ejercicio_key]
            es_plancha = ejercicio_key == '0'

            if resultado.pose_landmarks and len(resultado.pose_landmarks) > 0:
                lm = resultado.pose_landmarks[0]
                dibujar_esqueleto(frame, lm)
                angulo, contador, feedback = obj.procesar(lm)
                barra_inferior(frame, contador, angulo, feedback,
                               unidad='seg' if es_plancha else 'reps')
            else:
                h, w = frame.shape[:2]
                cv2.putText(frame, 'No se detecta cuerpo...',
                            (w//2-180, h//2),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.90, ROJO, 2)
                barra_inferior(frame, 0, 0, 'Posicionate frente a la camara')

            barra_superior(frame, nombre, musculo)
            menu_ejercicios(frame, ejercicio_key)
            cv2.imshow('FitAI Trainer', frame)

            tecla = cv2.waitKey(10) & 0xFF
            if tecla == ord('q'):
                break
            elif tecla == ord('r'):
                obj.__init__()
            elif tecla == ord('f'):
                fullscreen = not fullscreen
                val = cv2.WINDOW_FULLSCREEN if fullscreen else cv2.WINDOW_NORMAL
                cv2.setWindowProperty('FitAI Trainer', cv2.WND_PROP_FULLSCREEN, val)
            else:
                for k in EJERCICIOS:
                    if tecla == ord(k):
                        ejercicio_key = k
                        break

    cap.release()
    cv2.destroyAllWindows()
    print('¡Sesión terminada! Buen entrenamiento.')

if __name__ == '__main__':
    main()