from modelos import Ruta, Horario


rutas = [
    Ruta(1, "Guatemala", "Escuintla"),
    Ruta(2, "Guatemala", "Quetzaltenango"),
    Ruta(3, "Antigua Guatemala", "Puerto San José"),
    Ruta(4, "Guatemala", "Zacapa")
]


horarios = [
    Horario(1, rutas[0], "2026-05-15", "08:00", "10:00", 75.00, 10),
    Horario(2, rutas[0], "2026-05-15", "14:00", "16:00", 75.00, 8),
    Horario(3, rutas[1], "2026-05-16", "06:00", "11:00", 150.00, 12),
    Horario(4, rutas[2], "2026-05-17", "09:00", "12:00", 100.00, 6),
    Horario(5, rutas[3], "2026-05-18", "07:30", "12:30", 130.00, 15)
]


clientes = []

boletos = []

reservas = []