from pedido import Pedido
from datos import pedidos

def buscar_pedidos(pedidos: list[Pedido], estado: int):
    """Genera los pedidos que tienen el estado indicado."""
    for pedido in pedidos:
        if pedido.estado == estado:
            yield pedido


def main() -> None:
    """Realiza diferentes operaciones sobre una lista de pedidos."""


    # 1. Obtener los pedidos pendientes
    pendientes = list(filter(lambda p: p.estado == 0, pedidos))

    print("\nPedidos pendientes:")
    for pedido in pendientes:
        print(pedido)

    # 2. Obtener los nombres de los clientes
    clientes = list(map(lambda p: p.cliente, pedidos))

    print("\nClientes:")
    print(clientes)

    # 3. Ordenar los pedidos de mayor a menor importe
    ordenados = sorted(pedidos, key=lambda p: p.importe, reverse=True)

    print("\nPedidos ordenados por importe:")
    for pedido in ordenados:
        print(pedido)

    # 4. Aplicar el descuento a los pedidos
    print("\nImportes finales:")
    for pedido in pedidos:
        print(f"{pedido.codigo}: {pedido.calcular_importe_final():.2f} €")

    # 5. Crear un diccionario con los códigos e importes finales
    importes = {
        p.codigo: p.calcular_importe_final()
        for p in pedidos
    }

    print("\nDiccionario de importes finales:")
    print(importes)

    # 6. Consultar los pedidos de un determinado estado
    print("\n0 - Pendiente")
    print("1 - Enviado")
    print("2 - Entregado")

    try:
        estado = int(input("Introduce el código del estado: "))

        if estado not in (0, 1, 2):
            raise ValueError("Estado no válido.")

    except ValueError:
        print("Debes introducir un código de estado válido.")
        return

    generador = buscar_pedidos(pedidos, estado)

    try:
        while True:
            print(next(generador))
            input("Pulsa Intro para consultar el siguiente pedido...")
    except StopIteration:
        print("No hay más pedidos.")


if __name__ == "__main__":
    main()