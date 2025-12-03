# Clase CuentaCorriente
# Simula una cuenta bancaria sencilla usando POO.

import random  # Para generar números de cuenta aleatorios

class CuentaCorriente:
    # Constructor de la clase
    def __init__(self, titular, saldo_inicial=0):
        # Atributos encapsulados (protegidos con guion bajo)
        self._titular = titular
        self._saldo = saldo_inicial
        
        # Generar número de cuenta aleatorio automáticamente
        self._numero_cuenta = random.randint(10000000, 99999999)

    # Método para ingresar dinero a la cuenta
    def set_ingreso(self, monto):
        if monto > 0:
            self._saldo += monto
            print(f"Ingreso exitoso: +${monto}")
        else:
            print("Error: El monto del ingreso debe ser positivo.")

    # Método para retirar dinero
    def set_retiro(self, monto):
        if monto <= 0:
            print("Error: El monto debe ser mayor a cero.")
            return

        if monto > self._saldo:
            print("Error: Fondos insuficientes para retirar.")
        else:
            self._saldo -= monto
            print(f"Retiro exitoso: -${monto}")

    # Método para consultar el saldo actual
    def get_saldo(self):
        return self._saldo

    # Método estático para realizar transferencias
    @staticmethod
    def transferencia(cuenta_origen, cuenta_destino, monto):
        print("\n--- PROCESO DE TRANSFERENCIA ---")

        # Validaciones básicas
        if monto <= 0:
            print("Error: El monto de transferencia debe ser positivo.")
            return

        if monto > cuenta_origen._saldo:
            print("Error: La cuenta origen no tiene suficiente saldo.")
            return

        # Realizar la transferencia
        cuenta_origen._saldo -= monto
        cuenta_destino._saldo += monto

        print(f"Transferencia realizada: ${monto}")
        print(f"De: {cuenta_origen._titular} → Para: {cuenta_destino._titular}")

    # Mostrar información completa de la cuenta
    def mostrar_info(self):
        print("\n----- Información de la Cuenta -----")
        print(f"Titular: {self._titular}")
        print(f"Número de Cuenta: {self._numero_cuenta}")
        print(f"Saldo Actual: ${self._saldo}")
