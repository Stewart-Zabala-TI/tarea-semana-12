class ColaSoporte:
    def __init__(self):
        self._tickets = []

    def agregar_ticket(self, codigo: str, prioridad :str) -> None:
        if prioridad not in ("alta", "normal"):
            raise ValueError(f"Prioridad {prioridad} no valido")
        if not codigo or not codigo.strip():
            raise ValueError(f"Codigo {codigo} no valido")
        if prioridad == "alta":
            self._tickets.insert(0, codigo)
        else:
            self._tickets.append(codigo)

    def atender_siguiente(self) -> str:
        if not self._tickets:
            raise IndexError
        return self._tickets.pop(0)

    def pendientes(self) -> int:
        return len(self._tickets)