# Programa principal para probar la clase CuentaCorriente

from Cuentacorriente import CuentaCorriente

# Crear dos cuentas como pide el taller
cuenta_juan = CuentaCorriente("Juan Gómez", 500)
cuenta_maria = CuentaCorriente("María López", 300)

# Mostrar información inicial
print(" ESTADO INICIAL DE LAS CUENTAS ")
cuenta_juan.mostrar_info()
cuenta_maria.mostrar_info()

# Operaciones solicitadas
print("\n OPERACIONES ")

# Juan ingresa dinero
cuenta_juan.set_ingreso(200)

# María retira dinero
cuenta_maria.set_retiro(50)

# Transferencia de Juan a María
CuentaCorriente.transferencia(cuenta_juan, cuenta_maria, 300)

# Mostrar estado final
print("\n ESTADO FINAL DE LAS CUENTAS ")
cuenta_juan.mostrar_info()
cuenta_maria.mostrar_info()
