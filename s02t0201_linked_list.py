class Node:
    # Constructor (corregido de 'date' a 'data')
    def __init__(self, data=None):
        self.data = data 
        self.next = None


# Protegemos las pruebas para que no se ejecuten al importar Node en otro archivo
if __name__ == "__main__":
    node_01 = Node("eggs")
    node_02 = Node("ham")
    node_03 = Node("bacon")

    print("--- Nodes sin enlazar ---")
    print(f"node 01: D:{node_01.data} - N:{node_01.next}")
    print(f"node 02: D:{node_02.data} - N:{node_02.next}")
    print(f"node 03: D:{node_03.data} - N:{node_03.next}")

    # Enlazando los nodos
    node_01.next = node_02
    node_02.next = node_03        

    print("\n--- Nodes enlazados ---")
    print(f"Node 01: D:{node_01.data} - N:{node_01.next}")
    print(f"Node 02: D:{node_02.data} - N:{node_02.next}")
    print(f"Node 03: D:{node_03.data} - N:{node_03.next}")

    # List Traversal (Recorrido de la lista)
    current = node_01
    while current:
        print(current.data, end=" -> ")
        current = current.next
    print("None")

