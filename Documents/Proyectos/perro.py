import time
import random

class RobotPaseador:
    def __init__(self, nombre_robot: str):
        self.nombre_robot = nombre_robot
        self.perro_actual = None
        self.estado_sistema = "Apagado"

    def iniciar_sistema(self):
        """1 - ejecutar inicio"""
        print(f"[{self.nombre_robot}]: Iniciando sistemas... BIOS OK. Sensores OK.")
        self.estado_sistema = "Activo"
        time.sleep(1)
        print("Sistemas en línea. Listo para la misión 'Paseo Seguro'.")

    def identificar_perro(self, nombre_perro: str, raza: str):
        """2 - ejecutar identificación del perro"""
        print(f"\n[Identificación]: Escaneando microchip...")
        time.sleep(1.5)
        self.perro_actual = {"nombre": nombre_perro, "raza": raza}
        print(f"Perro identificado: {self.perro_actual['nombre']} ({self.perro_actual['raza']}).")

    def preparar_perro(self):
        """3 - ejecutar preparación del perro"""
        if not self.perro_actual:
            print("Error: No hay perro identificado.")
            return
        
        print(f"\n[Preparación]: Colocando arnés y correa a {self.perro_actual['nombre']}...")
        time.sleep(1)
        print("Bolsas para residuos: Verificadas. Bebedero portátil: Cargado.")
        print("Preparación completada.")

    def verificar_clima(self) -> bool:
        """4 - ejecutar la verificación del clima del día"""
        print("\n[Clima]: Consultando servicios meteorológicos...")
        # Simulamos una probabilidad de mal clima
        clima_lluvioso = random.choice([True, False, False, False]) 
        
        if clima_lluvioso:
            print("Alerta: Se detecta lluvia intensa. Paseo pospuesto por seguridad.")
            return False
        else:
            print("Clima óptimo: Despejado, 22°C. Procediendo al paseo.")
            return True

    def realizar_paseo(self):
        """5 - ejecutar paseo"""
        print(f"\n[Paseo]: Iniciando recorrido con {self.perro_actual['nombre']}...")
        puntos_interes = ["Parque central", "Zona de hidratación", "Sendero de olfato"]
        
        for punto in puntos_interes:
            print(f"Visitando: {punto}...")
            time.sleep(1)
        
        print("Paseo ejecutado con éxito. Nivel de felicidad canina: 100%.")

    def volver_a_casa(self):
        """6 - ejecutar vuelta a casa"""
        print("\n[Regreso]: Calculando ruta de retorno...")
        time.sleep(1)
        print(f"Llegamos a casa. Retirando correa a {self.perro_actual['nombre']}.")

    def finalizar_paseo(self):
        """7 - fin de paseo"""
        print("\n[Fin]: Generando reporte para el dueño...")
        print("Paseo finalizado sin incidentes. Robot entrando en modo de carga.")
        self.estado_sistema = "Standby"

# --- EJECUCIÓN DEL PROGRAMA ---

if __name__ == "__main__":
    # Instanciamos al robot
    mi_robot = RobotPaseador(nombre_robot="Walk-E 3000")

    # Ejecución siguiendo tu seudocódigo
    mi_robot.iniciar_sistema()
    mi_robot.identificar_perro("Firulais", "Golden Retriever")
    mi_robot.preparar_perro()

    if mi_robot.verificar_clima():
        mi_robot.realizar_paseo()
        mi_robot.volver_a_casa()
        mi_robot.finalizar_paseo()
    else:
        print("Ejecución abortada por condiciones climáticas.")