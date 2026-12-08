# Creando la clase de una lista enlazada
class SinglyLinkedList:
    # Constructor de la clase de una lista enlazada
    # Consturctor de la clase de una lista enlazada
    def __init__(self):
        self.head = None
        self.tail = None
@@ -15,51 +15,63 @@ def search(self, data):
        if self.head is None:
            return None

        target = data.lower() if isinstance(data, str) else data
        for value in self.head.iter():
            if value.lower() == data.lower():
                return value
        return None

    # Metodo de insercion de Nodo en la lista
    def append(self, data):
        # Creo el nodo
        new_node = Node(data)

        # Si hay un Tail, el nuevo nodo
        # Pasa a ser el nuevo Tail
        if self.tail:
            self.tail.next = new_node
            self.tail = new_node
        # Si no hay un tail
        else:
            self.tail = new_node
            self.head = new_node

        # Se incrementa size en 1
        self.size += 1

    # Insertando en posicion intermedia
    # [A->B->C] -1
    # [0 1 2]
    # size = 3
    def append_at_location(self, data, index):
        if index < 1 or index > self.size + 1:
            raise IndexError(f"Indice {index} fuera de rango")

        # Crear un nuevo nodo
        new_node = Node(data)

        # Insertar al inicio
        if index == 1:
            new_node.next = self.head
            self.head = new_node
            if self.tail is None:
            if self.tail == None:
                self.tail = new_node
            # Incremento en 1 el tamaño
            self.size += 1
            return

        # Creando variables de control
        # para las inserciones intermedias
        current = self.head
        prev = None
        position = 1

        # Traversal (recorrido)
        while current is not None and position < index:
            prev = current
            current = current.next
            position += 1

        # Si llegamos al final
        # Llegando a la posiscion
        # Estoy al final?
        if current is None:
            prev.next = new_node
            self.tail = new_node
@@ -78,27 +90,35 @@ def print_list(self):
            current = current.next


# 1 Creo funcion principal
def main():
    # Creando una instancia de una lista enlazada
    my_list = SinglyLinkedList()

    # Agregar elementos a la lista
    my_list.append("Strong bread flour")
    my_list.append("Fresh baker's yeast")
    my_list.append("Sugar")
    my_list.append("Eggs")

    # Imprimiendo lista
    my_list.print_list()

    print("\n Insertando dato intermedio")
    print("\n--- Insertando daro intermedio")

    my_list.append_at_location("salt", 2)
    my_list.print_list()

    print("\n Probando busqueda")
    # probando la funcion de busqueda
    data_to_search = ["salt", "pepper", "sugar"]
    for data in data_to_search:
        found_value = my_list.search(data)
        if found_value is not None:
            print(f"🟢 Se encontro en la lista: {found_value}")
        if found_value:
            print(f"🟢Se encontro en la lista: {found_value}")
        else:
            print(f"🔴 No se encontro en la lista: {data}")
            print(f"🔴No se encontro en la lista: {data}")


# Evaluo el valor de __name__
if __name__ == "__main__":
    main()