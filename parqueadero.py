import math
class TarifadorParqueadero:
    def __init__(self, tarifa_hora: float):
        self.tarifa_hora = tarifa_hora

    @property
    def tarifa_hora(self):
        return self._tarifa_hora

    @tarifa_hora.setter
    def tarifa_hora(self, hora):
        if hora <= 0:
            raise ValueError
        self._tarifa_hora = hora

    def calcular_monto(self, minutos: int, es_estudiante: bool = False) -> float:
        if minutos < 0:
            raise ValueError
        if minutos <= 15:
            return 0.0
        horas = math.ceil(minutos / 60)
        monto = horas * self.tarifa_hora
        if es_estudiante:
            monto = round(monto * 0.8, 2)
        return float(round(monto, 2))

