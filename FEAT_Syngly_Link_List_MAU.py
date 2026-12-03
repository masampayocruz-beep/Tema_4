# Importando clase Node 
from s02t0201_linked_list import Node

# Creando la clase de una lista enlazada
class SinglyLinkedList:
    # Consturctor de la clase de una lista enlazada
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    # Busqueda de dato en la lista
    def search(self, data):
        current = self.head
        while current:
            if current.data.lower() == data.lower():
                return current.data
            current = current.next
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
        self.size +=1

    #Insertando en posicion intermedia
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
            if self.tail == None:
                self.tail = new_node
            # Incremento en 1 el tamaño    
            self.size += 1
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
        # Llegando a la posiscion
        # Estoy al final?
        if current is None:
            prev.next = new_node
            self.tail = new_node
            self.size += 1
            return 

        # Si llegamos a una posicion intermedia
        new_node.next = current
        prev.next = new_node
        self.size += 1

    #Borrando el primer elemento de la lista
    def delete_first_node(self):
        #Esta vacia la lista
        if self.head is Node:
            print("Lista vacia, no se puede eliminar nodo")
            return None
        deleted_data = self.head.data
        self.head = self.head.next
        #Quedo la listif a vacia ahora?
        if self.head is None:
            self.tail = None
        #Actualizando propiedad size
        self.size -= 1
        # Retornamos el dato del nodo que borramos
        return deleted_data

    #Borrando el ultimo elemento de la lista
    def delete_last_node(self):
        #Si la lista esta vacia, no se puede borrar
        if self.head is None:
            print("Lista vacia, no se puede eliminar nodo")
            return None
        #Si la lsita tiene un solo elemento
        if self.head.next is None:
            deleted_data = self.head.data
            self.head = None
            self.tail = None
            self.size -= 1
            return deleted_data
        # Cuando la lista tiene mas de un nodo
        current = self.head
        # Recorremos 
        while current.next.next:
            current = current.next
        deleted_data = current.next.data
        current.next = None
        self.tail = current
        self.size -= 1
        return deleted_data

    #Eliminando un nodo por su valor
    def delete_by_value(self, value):
        # CASO 1. Si la lista esta vacia no se puede eliminar nada 
        if self.head is None:
            print("Lísta vacia no se puede borrar nada")
            return None
        # CASO 2. Si el nodo a eliminar es el primer nodo 
        if self.head.data == value:
            return self.delete_first_node()
        # CASO 3. Que el nodo a borrar este en medio de la lista
        # Nos posiciomamons en el primer nodo
        current = self.head
        # Iterar
        while current.next and current.next.data != value:
            current = current.next
            #Si lleganmos al final y no se enconntor el valor
            if current.next is None:
                print(f"No se encontro el valor {value} en la lista")
            return None
        #Si se encontro el valor 
        deleted_value = current.next.data  
        current.next = current.next.next
        # Si el nodo a eliminarse es el ultimo 
        # Se actualiza el tail
        if current.next is None:
            self.tail = current
        self.size -= 1
        return deleted_value

    def print_list(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

# 1 Creo funcion principal 
def main():
    # Creando una instancia de una lista enlazada
    my_list = SinglyLinkedList()

    # Agregar elementos a la lista 
    my_list.append("Strong bread flour")
    my_list.append("Fresh baker's yeast")
    my_list.append("Sugar")
    my_list.append("Eggs")
    
    # Borrando el primer nodo de la lista
    del_value = my_list.delete_by_value("Strong bread flour")
    if del_value is not None:
            print(f"Se elimino el nodo con valor: {del_value}")
    else:
        print(f"No se encontro valor a borrar")

# Imprimiendo lista
    my_list.print_list()

    print("\n--- Insertando daro intermedio")

    my_list.append_at_location("Salt", 2)
    my_list.print_list()

    #Probando la función de busqueda
    data_to_search = ["salt", "Pepper", "Sugar"]
    for data in data_to_search:
        found_value = my_list.search(data)
        if found_value :
            print(f"🌟Se encontro en la lista: {found_value}")
        else:
            print(f"😡Elemento no encontrado: {data}")

# Evaluo el valor de __name__
if __name__ == "__main__":
    main()