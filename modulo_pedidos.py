def proc(x, y, z):
    lineas = []
    total = 0

    for pedido in x:
        cantidad = pedido["c"]
        if cantidad <= 0:
            continue

        subtotal = pedido["p"] * cantidad
        subtotal = aplicar_descuento_cliente(subtotal, y)
        subtotal = aplicar_recargo_clase(subtotal, pedido.get("cl", "normal"))
        subtotal = aplicar_gastos_envio(subtotal, z)

        if cantidad >= 10:
            subtotal -= 3

        lineas.append(pedido["n"] + ":" + str(round(subtotal, 2)))
        total += subtotal

    if not lineas:
        return "sin pedidos"

    return " | ".join(lineas) + " | TOTAL=" + str(round(total, 2))


def aplicar_descuento_cliente(subtotal, tipo_cliente):
    if tipo_cliente == "VIP":
        return subtotal - (subtotal * 0.2)
    if tipo_cliente == "REG":
        return subtotal - (subtotal * 0.1)
    return subtotal


def aplicar_recargo_clase(subtotal, clase_pedido):
    if clase_pedido == "fragil":
        return subtotal + 5
    if clase_pedido == "urgente":
        return subtotal + 10
    return subtotal


def aplicar_gastos_envio(subtotal, destino):
    if destino == "MAD":
        return subtotal + 3
    if destino == "BCN":
        return subtotal + 4
    if destino == "VAL":
        return subtotal + 5
    return subtotal + 7
