from servicios import (
    ClienteServicio,
    RutaServicio,
    HorarioServicio,
    BoletoServicio,
    ReservaServicio
)


cliente_servicio = ClienteServicio()
ruta_servicio = RutaServicio()
horario_servicio = HorarioServicio()
boleto_servicio = BoletoServicio()
reserva_servicio = ReservaServicio()


def pausar():
    input("\nPresione Enter para continuar...")


def leer_entero(mensaje):
    try:
        return int(input(mensaje))
    except ValueError:
        print("Error: debe ingresar un número entero.")
        return None


def leer_decimal(mensaje):
    try:
        return float(input(mensaje))
    except ValueError:
        print("Error: debe ingresar un número decimal válido.")
        return None


def mostrar_menu_principal():
    print("\n========================================")
    print("        SISTEMA LÍNEA DE TRENES")
    print("========================================")
    print("1. Gestión de clientes")
    print("2. Compra de boletos")
    print("3. Reservas")
    print("4. Administración")
    print("0. Salir")
    print("========================================")


def mostrar_menu_clientes():
    print("\n========== GESTIÓN DE CLIENTES ==========")
    print("1. Registrar cliente")
    print("2. Listar clientes")
    print("0. Regresar")


def mostrar_menu_boletos():
    print("\n========== COMPRA DE BOLETOS ==========")
    print("1. Ver horarios disponibles")
    print("2. Comprar boleto")
    print("3. Listar boletos comprados")
    print("0. Regresar")


def mostrar_menu_reservas():
    print("\n========== RESERVAS ==========")
    print("1. Crear reserva")
    print("2. Listar reservas")
    print("3. Confirmar reserva")
    print("4. Cancelar reserva")
    print("0. Regresar")


def mostrar_menu_administracion():
    print("\n========== ADMINISTRACIÓN ==========")
    print("1. Listar rutas")
    print("2. Crear ruta")
    print("3. Listar horarios")
    print("4. Crear horario")
    print("5. Actualizar precio de horario")
    print("6. Actualizar hora de salida")
    print("7. Actualizar hora de llegada")
    print("8. Actualizar asientos disponibles")
    print("0. Regresar")


def listar_clientes():
    clientes = cliente_servicio.listar_clientes()

    if len(clientes) == 0:
        print("\nNo hay clientes registrados.")
    else:
        print("\nClientes registrados:")
        for cliente in clientes:
            print(cliente.mostrar_info())


def listar_rutas():
    rutas = ruta_servicio.listar_rutas()

    if len(rutas) == 0:
        print("\nNo hay rutas registradas.")
    else:
        print("\nRutas registradas:")
        for ruta in rutas:
            print(ruta.mostrar_info())


def listar_horarios():
    horarios = horario_servicio.listar_horarios()

    if len(horarios) == 0:
        print("\nNo hay horarios registrados.")
    else:
        print("\nHorarios disponibles:")
        for horario in horarios:
            print(horario.mostrar_info())


def menu_clientes():
    while True:
        mostrar_menu_clientes()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Ingrese el nombre del cliente: ")
            correo = input("Ingrese el correo del cliente: ")

            cliente = cliente_servicio.registrar_cliente(nombre, correo)

            print("\nCliente registrado correctamente.")
            print(cliente.mostrar_info())
            pausar()

        elif opcion == "2":
            listar_clientes()
            pausar()

        elif opcion == "0":
            break

        else:
            print("Opción no válida.")
            pausar()


def menu_boletos():
    while True:
        mostrar_menu_boletos()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            listar_horarios()
            pausar()

        elif opcion == "2":
            listar_clientes()
            id_cliente = leer_entero("\nIngrese el ID del cliente: ")

            if id_cliente is None:
                pausar()
                continue

            listar_horarios()
            id_horario = leer_entero("\nIngrese el ID del horario: ")

            if id_horario is None:
                pausar()
                continue

            print("\nFormas de pago disponibles:")
            print("1. Efectivo")
            print("2. Tarjeta")
            print("3. Transferencia")

            opcion_pago = input("Seleccione la forma de pago: ")

            if opcion_pago == "1":
                forma_pago = "Efectivo"
            elif opcion_pago == "2":
                forma_pago = "Tarjeta"
            elif opcion_pago == "3":
                forma_pago = "Transferencia"
            else:
                print("Forma de pago no válida.")
                pausar()
                continue

            boleto, mensaje = boleto_servicio.comprar_boleto(
                id_cliente,
                id_horario,
                forma_pago
            )

            print("\n" + mensaje)

            if boleto is not None:
                print(boleto.mostrar_info())

            pausar()

        elif opcion == "3":
            boletos = boleto_servicio.listar_boletos()

            if len(boletos) == 0:
                print("\nNo hay boletos comprados.")
            else:
                print("\nBoletos comprados:")
                for boleto in boletos:
                    print(boleto.mostrar_info())

            pausar()

        elif opcion == "0":
            break

        else:
            print("Opción no válida.")
            pausar()


def menu_reservas():
    while True:
        mostrar_menu_reservas()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            listar_clientes()
            id_cliente = leer_entero("\nIngrese el ID del cliente: ")

            if id_cliente is None:
                pausar()
                continue

            listar_horarios()
            id_horario = leer_entero("\nIngrese el ID del horario: ")

            if id_horario is None:
                pausar()
                continue

            print("\nFormas de pago disponibles:")
            print("1. Efectivo")
            print("2. Tarjeta")
            print("3. Transferencia")

            opcion_pago = input("Seleccione la forma de pago: ")

            if opcion_pago == "1":
                forma_pago = "Efectivo"
            elif opcion_pago == "2":
                forma_pago = "Tarjeta"
            elif opcion_pago == "3":
                forma_pago = "Transferencia"
            else:
                print("Forma de pago no válida.")
                pausar()
                continue

            reserva, mensaje = reserva_servicio.crear_reserva(
                id_cliente,
                id_horario,
                forma_pago
            )

            print("\n" + mensaje)

            if reserva is not None:
                print(reserva.mostrar_info())

            pausar()

        elif opcion == "2":
            reservas = reserva_servicio.listar_reservas()

            if len(reservas) == 0:
                print("\nNo hay reservas registradas.")
            else:
                print("\nReservas registradas:")
                for reserva in reservas:
                    print(reserva.mostrar_info())

            pausar()

        elif opcion == "3":
            id_reserva = leer_entero("Ingrese el ID de la reserva a confirmar: ")

            if id_reserva is not None:
                confirmada, mensaje = reserva_servicio.confirmar_reserva(id_reserva)
                print("\n" + mensaje)

            pausar()

        elif opcion == "4":
            id_reserva = leer_entero("Ingrese el ID de la reserva a cancelar: ")

            if id_reserva is not None:
                cancelada, mensaje = reserva_servicio.cancelar_reserva(id_reserva)
                print("\n" + mensaje)

            pausar()

        elif opcion == "0":
            break

        else:
            print("Opción no válida.")
            pausar()


def menu_administracion():
    while True:
        mostrar_menu_administracion()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            listar_rutas()
            pausar()

        elif opcion == "2":
            origen = input("Ingrese el origen de la ruta: ")
            destino = input("Ingrese el destino de la ruta: ")

            ruta = ruta_servicio.crear_ruta(origen, destino)

            print("\nRuta creada correctamente.")
            print(ruta.mostrar_info())
            pausar()

        elif opcion == "3":
            listar_horarios()
            pausar()

        elif opcion == "4":
            listar_rutas()

            id_ruta = leer_entero("\nIngrese el ID de la ruta: ")

            if id_ruta is None:
                pausar()
                continue

            fecha = input("Ingrese la fecha del horario, ejemplo 2026-05-20: ")
            hora_salida = input("Ingrese la hora de salida, ejemplo 08:00: ")
            hora_llegada = input("Ingrese la hora de llegada, ejemplo 10:30: ")
            precio = leer_decimal("Ingrese el precio: ")

            if precio is None:
                pausar()
                continue

            asientos = leer_entero("Ingrese los asientos disponibles: ")

            if asientos is None:
                pausar()
                continue

            horario, mensaje = horario_servicio.crear_horario(
                id_ruta,
                fecha,
                hora_salida,
                hora_llegada,
                precio,
                asientos
            )

            print("\n" + mensaje)

            if horario is not None:
                print(horario.mostrar_info())

            pausar()

        elif opcion == "5":
            listar_horarios()
            id_horario = leer_entero("\nIngrese el ID del horario: ")

            if id_horario is None:
                pausar()
                continue

            nuevo_precio = leer_decimal("Ingrese el nuevo precio: ")

            if nuevo_precio is None:
                pausar()
                continue

            actualizado, mensaje = horario_servicio.actualizar_precio(
                id_horario,
                nuevo_precio
            )

            print("\n" + mensaje)
            pausar()

        elif opcion == "6":
            listar_horarios()
            id_horario = leer_entero("\nIngrese el ID del horario: ")

            if id_horario is None:
                pausar()
                continue

            nueva_hora = input("Ingrese la nueva hora de salida: ")

            actualizado, mensaje = horario_servicio.actualizar_hora_salida(
                id_horario,
                nueva_hora
            )

            print("\n" + mensaje)
            pausar()

        elif opcion == "7":
            listar_horarios()
            id_horario = leer_entero("\nIngrese el ID del horario: ")

            if id_horario is None:
                pausar()
                continue

            nueva_hora = input("Ingrese la nueva hora de llegada: ")

            actualizado, mensaje = horario_servicio.actualizar_hora_llegada(
                id_horario,
                nueva_hora
            )

            print("\n" + mensaje)
            pausar()

        elif opcion == "8":
            listar_horarios()
            id_horario = leer_entero("\nIngrese el ID del horario: ")

            if id_horario is None:
                pausar()
                continue

            nuevos_asientos = leer_entero("Ingrese la nueva cantidad de asientos: ")

            if nuevos_asientos is None:
                pausar()
                continue

            actualizado, mensaje = horario_servicio.actualizar_asientos(
                id_horario,
                nuevos_asientos
            )

            print("\n" + mensaje)
            pausar()

        elif opcion == "0":
            break

        else:
            print("Opción no válida.")
            pausar()


def main():
    while True:
        mostrar_menu_principal()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            menu_clientes()

        elif opcion == "2":
            menu_boletos()

        elif opcion == "3":
            menu_reservas()

        elif opcion == "4":
            menu_administracion()

        elif opcion == "0":
            print("\nGracias por usar el sistema de Línea de Trenes.")
            break

        else:
            print("Opción no válida.")
            pausar()


if __name__ == "__main__":
    main()