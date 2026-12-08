# Importar el elemento Nodo 
from s02t0201_linked_list import Node

# Empezar la definicion 
class Stack:
    # Constructor de la clase Stack
    def __init__(self):
        self.top = None
        self.size = 0

    # Verifica si esta vacia 
    # Si el stack esta vacio tiene que retornar a verdadero
    def is_empty(self):
        return self.size == 0

    # Metodo Push
    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        self.size += 1

    # Metodo Pop
    def pop(self):
        # Si esta vacio el stack
        if self.is_empty():
            return None 
        # Tomo la lista de referencia 
        popped_value = self.top.data 
        self.top = self.top.next
        self.size -= 1
        return popped_value 

    # Peek()
    # La operacion nos permite inspeccionar el elemento top
    def peek(self):
        if self.is_empty():
            return None
        return self.top.data

    # Borrado de la pila 
    def clear(self):
        self.top = None
        self.size = 0

    # Retornar el tamaño de la pila 
    def get_size(self):
        return self.size

    # Imprima el stack
    def print_stack(self):
        current = self.top
        stack_values = []
        while current:
            stack_values.append(current.data)
            current = current.next
        print(stack_values) 

# Crear una funcion principal 
def main():
    # Creo el stack
    book_stack = Stack()
    # Agregar Libros
    book_stack.push("Investor Coach")
    book_stack.push("Vivir de la Fibras")
    book_stack.push("Pequeño Cerdo capitalista ")
    book_stack.push("Money Coach")
    book_stack.push("Padre Riko, Padre Pobre")
    
    # Imprimir el stack 
    print("Para volverte maestro ")
    print("De las Finanzas personales")
    print("Debes de leer los libros en el siguente orden:")
    while not book_stack.is_empty():
        print(book_stack.pop())

if __name__ == "__main__":
    main()