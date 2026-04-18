CLIENTE_VIP = "VIP"
CLIENTE_REGULAR = "REG"
DESTINOS_CON_GASTOS = {
    "MAD": 3,
    "BCN": 4,
    "VAL": 5,
}
RECARGOS_POR_CLASE = {
    "fragil": 5,
    "urgente": 10,
    "normal": 0,
}
DESCUENTOS_POR_CLIENTE = {
    CLIENTE_VIP: 0.20,
    CLIENTE_REGULAR: 0.10,
}
DESCUENTO_POR_MAYOR = 3
GASTOS_ENVIO_POR_DEFECTO = 7


def procesar_pedidos(pedidos, tipo_cliente, destino):
    """Procesa una colección de pedidos y devuelve un resumen textual.

    Args:
        pedidos (list[dict]): Lista de diccionarios con nombre (n), precio (p),
            cantidad (c) y clase opcional (cl).
        tipo_cliente (str): Código del cliente para aplicar descuentos.
        destino (str): Código del destino usado para sumar gastos de envío.

    Returns:
        str: Resumen de líneas de pedido y total acumulado. Si no hay pedidos
        válidos, devuelve el texto 'sin pedidos'.
    """
    lineas_resumen = []
    total_pedidos = 0

    for pedido in pedidos:
        cantidad = pedido["c"]
        if cantidad <= 0:
            # Se ignoran pedidos sin unidades porque no aportan al total.
            continue

        subtotal = pedido["p"] * cantidad
        subtotal = aplicar_descuento_cliente(subtotal, tipo_cliente)
        subtotal = aplicar_recargo_clase(subtotal, pedido.get("cl", "normal"))
        subtotal = aplicar_gastos_envio(subtotal, destino)
        subtotal = aplicar_descuento_por_cantidad(subtotal, cantidad)

        lineas_resumen.append(formatear_linea_resumen(pedido["n"], subtotal))
        total_pedidos += subtotal

    if not lineas_resumen:
        return "sin pedidos"

    return " | ".join(lineas_resumen) + f" | TOTAL={round(total_pedidos, 2)}"


def aplicar_descuento_cliente(subtotal, tipo_cliente):
    """Aplica el descuento comercial según el tipo de cliente."""
    descuento = DESCUENTOS_POR_CLIENTE.get(tipo_cliente, 0)
    return subtotal - (subtotal * descuento)


def aplicar_recargo_clase(subtotal, clase_pedido):
    # Los recargos quedan centralizados en una estructura de datos para evitar
    # cadenas de if/elif dispersas en el flujo principal.
    recargo = RECARGOS_POR_CLASE.get(clase_pedido, 0)
    return subtotal + recargo


def aplicar_gastos_envio(subtotal, destino):
    gastos_envio = DESTINOS_CON_GASTOS.get(destino, GASTOS_ENVIO_POR_DEFECTO)
    return subtotal + gastos_envio


def aplicar_descuento_por_cantidad(subtotal, cantidad):
    if cantidad >= 10:
        return subtotal - DESCUENTO_POR_MAYOR
    return subtotal


def formatear_linea_resumen(nombre_producto, subtotal):
    return f"{nombre_producto}:{round(subtotal, 2)}"
