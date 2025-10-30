class Cliente:
    lista_compra=[]

    def __init__(self, nombre:str, mail:str, direccion:str, edad:int = 0) ->None:
        self.nombre = nombre
        self.mail = mail
        self.direccion = direccion
        self.edad = edad

    def __str__(self):
        return "Soy {self.nombre} mi mail es {self.mail} vivo en {self.direccion} y tengo {self.edad} años de edad."


    def comprar(self,objeto:str) -> list:
       return self.lista_compra.append(objeto)

    def eliminar_objeto_de_la_compra(self,objeto:str)-> None:
        if objeto in self.lista_compra:
            self.lista_compra.remove(objeto)    

    def mostrar_lista_compra(self):
        print(self.lista_compra)

