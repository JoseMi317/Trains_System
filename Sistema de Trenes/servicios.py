from modelos import Cliente, Ruta, Horario, Boleto, Reserva
from datos import clientes, rutas, horarios, boletos, reservas


class ClienteServicio:
    def registrar_cliente(self, nombre, correo):
        id_cliente = len(clientes) + 1
        cliente = Cliente(id_cliente, nombre, correo)
        clientes.append(cliente)
        return cliente

    def listar_clientes(self):
        return clientes

    def buscar_cliente_por_id(self, id_cliente):
        for cliente in clientes:
            if cliente.id_cliente == id_cliente:
                return cliente
        return None


class RutaServicio:
    def listar_rutas(self):
        return rutas

    def buscar_ruta_por_id(self, id_ruta):
        for ruta in rutas:
            if ruta.id_ruta == id_ruta:
                return ruta
        return None

    def crear_ruta(self, origen, destino):
        id_ruta = len(rutas) + 1
        ruta = Ruta(id_ruta, origen, destino)
        rutas.append(ruta)
        return ruta


class HorarioServicio:
    def listar_horarios(self):
        return horarios

    def buscar_horario_por_id(self, id_horario):
        for horario in horarios:
            if horario.id_horario == id_horario:
                return horario
        return None

    def crear_horario(self, id_ruta, fecha, hora_salida, hora_llegada, precio, asientos_disponibles):
        ruta_servicio = RutaServicio()
        ruta = ruta_servicio.buscar_ruta_por_id(id_ruta)

        if ruta is None:
            return None, "La ruta seleccionada no existe."

        if precio <= 0:
            return None, "El precio debe ser mayor que cero."

        if asientos_disponibles <= 0:
            return None, "Los asientos disponibles deben ser mayores que cero."

        id_horario = len(horarios) + 1

        horario = Horario(
            id_horario,
            ruta,
            fecha,
            hora_salida,
            hora_llegada,
            precio,
            asientos_disponibles
        )

        horarios.append(horario)

        return horario, "Horario creado correctamente."

    def actualizar_precio(self, id_horario, nuevo_precio):
        horario = self.buscar_horario_por_id(id_horario)

        if horario is None:
            return False, "El horario seleccionado no existe."

        if nuevo_precio <= 0:
            return False, "El precio debe ser mayor que cero."

        horario.precio = nuevo_precio
        return True, "Precio actualizado correctamente."

    def actualizar_hora_salida(self, id_horario, nueva_hora_salida):
        horario = self.buscar_horario_por_id(id_horario)

        if horario is None:
            return False, "El horario seleccionado no existe."

        horario.hora_salida = nueva_hora_salida
        return True, "Hora de salida actualizada correctamente."

    def actualizar_hora_llegada(self, id_horario, nueva_hora_llegada):
        horario = self.buscar_horario_por_id(id_horario)

        if horario is None:
            return False, "El horario seleccionado no existe."

        horario.hora_llegada = nueva_hora_llegada
        return True, "Hora de llegada actualizada correctamente."

    def actualizar_asientos(self, id_horario, nuevos_asientos):
        horario = self.buscar_horario_por_id(id_horario)

        if horario is None:
            return False, "El horario seleccionado no existe."

        if nuevos_asientos < 0:
            return False, "Los asientos no pueden ser negativos."

        horario.asientos_disponibles = nuevos_asientos
        return True, "Asientos actualizados correctamente."


class BoletoServicio:
    def comprar_boleto(self, id_cliente, id_horario, forma_pago):
        cliente_servicio = ClienteServicio()
        horario_servicio = HorarioServicio()

        cliente = cliente_servicio.buscar_cliente_por_id(id_cliente)
        horario = horario_servicio.buscar_horario_por_id(id_horario)

        if cliente is None:
            return None, "El cliente seleccionado no existe."

        if horario is None:
            return None, "El horario seleccionado no existe."

        if horario.asientos_disponibles <= 0:
            return None, "No hay asientos disponibles para este horario."

        horario.reducir_asiento()

        id_boleto = len(boletos) + 1
        boleto = Boleto(id_boleto, cliente, horario, forma_pago)

        boletos.append(boleto)

        return boleto, "Boleto comprado correctamente."

    def listar_boletos(self):
        return boletos


class ReservaServicio:
    def crear_reserva(self, id_cliente, id_horario, forma_pago):
        cliente_servicio = ClienteServicio()
        horario_servicio = HorarioServicio()

        cliente = cliente_servicio.buscar_cliente_por_id(id_cliente)
        horario = horario_servicio.buscar_horario_por_id(id_horario)

        if cliente is None:
            return None, "El cliente seleccionado no existe."

        if horario is None:
            return None, "El horario seleccionado no existe."

        if horario.asientos_disponibles <= 0:
            return None, "No hay asientos disponibles para reservar."

        horario.reducir_asiento()

        id_reserva = len(reservas) + 1
        reserva = Reserva(id_reserva, cliente, horario, forma_pago)

        reservas.append(reserva)

        return reserva, "Reserva realizada correctamente."

    def listar_reservas(self):
        return reservas

    def buscar_reserva_por_id(self, id_reserva):
        for reserva in reservas:
            if reserva.id_reserva == id_reserva:
                return reserva
        return None

    def confirmar_reserva(self, id_reserva):
        reserva = self.buscar_reserva_por_id(id_reserva)

        if reserva is None:
            return False, "La reserva no existe."

        if reserva.estado == "Cancelada":
            return False, "No se puede confirmar una reserva cancelada."

        reserva.confirmar_reserva()
        return True, "Reserva confirmada correctamente."

    def cancelar_reserva(self, id_reserva):
        reserva = self.buscar_reserva_por_id(id_reserva)

        if reserva is None:
            return False, "La reserva no existe."

        if reserva.estado == "Cancelada":
            return False, "La reserva ya estaba cancelada."

        reserva.cancelar_reserva()
        return True, "Reserva cancelada correctamente."