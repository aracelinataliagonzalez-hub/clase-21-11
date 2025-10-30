from cliente import *

cliente_1 = Cliente ("Natalia", "nat@gmail.com", "calle123", 35)
print(cliente_1)

cliente_1.comprar("celular")
cliente_1.comprar("notebook")
cliente_1.mostrar_lista_compra()
cliente_1.eliminar_objeto_de_la_compra("celular")
cliente_1.mostrar_lista_compra()






