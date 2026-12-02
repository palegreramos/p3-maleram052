class Pedido:
    """Representa un pedido de una tienda."""

    def __init__(self, codigo: str, cliente: str, importe: float, estado: int):
        """Inicializa los atributos del pedido."""
        self.codigo = codigo
        self.cliente = cliente
        self.importe = importe

        if estado not in (0, 1, 2):
            raise ValueError("Estado no válido.")

        self.estado = estado

    def calcular_importe_final(self) -> float:
        """Aplica un descuento del 10 % si el importe es >= 100 €."""
        return self.importe * 0.9 if self.importe >= 100 else self.importe

    def descripcion_estado(self) -> str:
        """Devuelve la descripción del estado del pedido."""
        return ("Pendiente" if self.estado == 0 else
                "Enviado" if self.estado == 1 else
                "Entregado")

    def __str__(self) -> str:
        """Devuelve una representación del pedido."""
        return (f"{self.codigo} - {self.cliente} - "
                f"{self.importe:.2f} € - {self.descripcion_estado()}")