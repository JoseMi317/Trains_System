from datetime import datetime


class Cliente:
    def __init__(self, id_cliente, nombre, correo):
        self.id_cliente = id_cliente
        self.nombre = nombre
        self.correo = correo

    def mostrar_info(self):
        return f"ID: {self.id_cliente} | Nombre: {self.nombre} | Correo: {self.correo}"


class Ruta:
    def __init__(self, id_ruta, origen, destino):
        self.id_ruta = id_ruta
        self.origen = origen
        self.destino = destino

    def mostrar_info(self):
        return f"ID: {self.id_ruta} | {self.origen} -> {self.destino}"


class Horario:
    def __init__(self, id_horario, ruta, fecha, hora_salida, hora_llegada, precio, asientos_disponibles):
        self.id_horario = id_horario
        self.ruta = ruta
        self.fecha = fecha
        self.hora_salida = hora_salida
        self.hora_llegada = hora_llegada
        self.precio = precio
        self.asientos_disponibles = asientos_disponibles

    def mostrar_info(self):
        return (
            f"ID: {self.id_horario} | "
            f"Ruta: {self.ruta.origen} -> {self.ruta.destino} | "
            f"Fecha: {self.fecha} | "
            f"Salida: {self.hora_salida} | "
            f"Llegada: {self.hora_llegada} | "
            f"Precio: Q{self.precio:.2f} | "
            f"Asientos: {self.asientos_disponibles}"
        )

    def reducir_asiento(self):
        if self.asientos_disponibles > 0:
            self.asientos_disponibles -= 1
            return True
        return False

    def aumentar_asiento(self):
        self.asientos_disponibles += 1


class Boleto:
    def __init__(self, id_boleto, cliente, horario, forma_pago):
        self.id_boleto = id_boleto
        self.cliente = cliente
        self.horario = horario
        self.forma_pago = forma_pago
        self.fecha_compra = datetime.now()
        self.estado = "Comprado"

    def mostrar_info(self):
        return (
            f"\nBoleto #{self.id_boleto}\n"
            f"Cliente: {self.cliente.nombre}\n"
            f"Correo: {self.cliente.correo}\n"
            f"Ruta: {self.horario.ruta.origen} -> {self.horario.ruta.destino}\n"
            f"Fecha: {self.horario.fecha}\n"
            f"Hora de salida: {self.horario.hora_salida}\n"
            f"Hora de llegada: {self.horario.hora_llegada}\n"
            f"Precio: Q{self.horario.precio:.2f}\n"
            f"Forma de pago: {self.forma_pago}\n"
            f"Estado: {self.estado}\n"
            f"Fecha de compra: {self.fecha_compra.strftime('%Y-%m-%d %H:%M:%S')}\n"
        )


class Reserva:
    def __init__(self, id_reserva, cliente, horario, forma_pago):
        self.id_reserva = id_reserva
        self.cliente = cliente
        self.horario = horario
        self.forma_pago = forma_pago
        self.fecha_reserva = datetime.now()
        self.estado = "Reservado"

    def confirmar_reserva(self):
        self.estado = "Confirmada"

    def cancelar_reserva(self):
        if self.estado != "Cancelada":
            self.estado = "Cancelada"
            self.horario.aumentar_asiento()

    def mostrar_info(self):
        return (
            f"\nReserva #{self.id_reserva}\n"
            f"Cliente: {self.cliente.nombre}\n"
            f"Correo: {self.cliente.correo}\n"
            f"Ruta: {self.horario.ruta.origen} -> {self.horario.ruta.destino}\n"
            f"Fecha: {self.horario.fecha}\n"
            f"Hora de salida: {self.horario.hora_salida}\n"
            f"Hora de llegada: {self.horario.hora_llegada}\n"
            f"Precio: Q{self.horario.precio:.2f}\n"
            f"Forma de pago: {self.forma_pago}\n"
            f"Estado: {self.estado}\n"
            f"Fecha de reserva: {self.fecha_reserva.strftime('%Y-%m-%d %H:%M:%S')}\n"
        )