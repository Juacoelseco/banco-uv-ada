from db.operaciones_bd import listar_clientes


class Nodo:
    def __init__(self, cliente):
        self.cliente = cliente
        self.anterior = None
        self.siguiente = None


class ListaDoble:
    def __init__(self):
        self.cabeza = None
        self.cola = None
        self.tamano = 0

    def insertar(self, cliente):
        nuevo = Nodo(cliente)

        if self.cabeza is None:
            self.cabeza = nuevo
            self.cola = nuevo
        else:
            nuevo.anterior = self.cola
            self.cola.siguiente = nuevo
            self.cola = nuevo

        self.tamano += 1

    def recorrer_adelante(self):
        actual = self.cabeza

        while actual is not None:
            yield actual.cliente
            actual = actual.siguiente

    def recorrer_atras(self):
        actual = self.cola

        while actual is not None:
            yield actual.cliente
            actual = actual.anterior

    def buscar(self, documento):
        actual = self.cabeza

        while actual is not None:
            if actual.cliente["documento"] == documento:
                return actual

            actual = actual.siguiente

        return None

    def eliminar(self, documento):
        nodo = self.buscar(documento)

        if nodo is None:
            return False

        if nodo.anterior is not None:
            nodo.anterior.siguiente = nodo.siguiente
        else:
            self.cabeza = nodo.siguiente

        if nodo.siguiente is not None:
            nodo.siguiente.anterior = nodo.anterior
        else:
            self.cola = nodo.anterior

        self.tamano -= 1
        return True


def cargar_clientes():
    lista = ListaDoble()

    for cliente in listar_clientes():
        lista.insertar(cliente)

    return lista
