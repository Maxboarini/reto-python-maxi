def contar_caracteres(cadena):
    return len(cadena)


def calcular_promedio(lista):
    if len(lista) == 0:
        return 0
    return sum(lista) / len(lista)


def encontrar_duplicado(lista):
    vistos = set()
    for elemento in lista:
        if elemento in vistos:
            return elemento
        vistos.add(elemento)
    return None


def enmascarado_datos(valor):
    valor = str(valor)
    if len(valor) <= 4:
        return valor
    return "#" * (len(valor) - 4) + valor[-4:]


def es_anagrama(p1, p2):
    return sorted(p1.lower()) == sorted(p2.lower())


def buscar_nombre():
    nombres = input("Ingresa nombres separados por comas: ").split(",")
    nombres = [n.strip() for n in nombres]
    buscar = input("Nombre a buscar: ")
    if buscar in nombres:
        print("Encontrado")
    else:
        raise Exception("No está en la lista")


def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


def encontrar_puesto_empleado(nombre, apellido, empleados):
    for e in empleados:
        if e["nombre"] == nombre and e["apellido"] == apellido:
            return e["puesto"]
    return "No trabaja aquí"


cubo_numero = lambda x: x ** 3

resto_division = lambda a, b: a % b

numeros_pares = lambda lista: list(filter(lambda x: isinstance(x, int) and x % 2 == 0, lista))

numeros_suma = lambda lista: list(map(lambda x: x + 3, lista))

sumar_listas = lambda a, b: [x + y for x, y in zip(a, b)]


class Arbol:
    def __init__(self):
        self.tronco = 1
        self.ramas = []

    def crecer_tronco(self):
        self.tronco += 1

    def nueva_rama(self):
        self.ramas.append(1)

    def crecer_ramas(self):
        self.ramas = [r + 1 for r in self.ramas]

    def quitar_rama(self, pos):
        if 0 <= pos < len(self.ramas):
            self.ramas.pop(pos)

    def info_arbol(self):
        return {
            "tronco": self.tronco,
            "ramas": len(self.ramas),
            "longitudes": self.ramas
        }


class UsuarioBanco:
    def __init__(self, nombre, saldo, cuenta):
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta = cuenta

    def retirar_dinero(self, monto):
        if monto > self.saldo:
            raise Exception("Fondos insuficientes")
        self.saldo -= monto

    def transferir_dinero(self, otro, monto):
        if monto > otro.saldo:
            raise Exception("El otro usuario no tiene saldo suficiente")
        otro.saldo -= monto
        self.saldo += monto

    def agregar_dinero(self, monto):
        self.saldo += monto


def contar_palabras(texto):
    texto = texto.replace(".", "").lower().split()
    conteo = {}
    for p in texto:
        conteo[p] = conteo.get(p, 0) + 1
    return conteo


def reemplazar_palabras(texto, original, nueva):
    return texto.replace(original, nueva)


def eliminar_palabra(texto, palabra):
    palabras = texto.split()
    return " ".join([p for p in palabras if p != palabra])


def procesar_texto(texto, opcion, *args):
    if opcion == "contar":
        return contar_palabras(texto)
    elif opcion == "reemplazar":
        return reemplazar_palabras(texto, args[0], args[1])
    elif opcion == "eliminar":
        return eliminar_palabra(texto, args[0])
    else:
        raise Exception("Opción inválida")
