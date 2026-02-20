class Api_lista_autores:
    def __init__(self):
        self.Api_lista_autores= []
    
    def guardar_autor(self, lista_autor):
        datos_nuevos=[lista_autor.get_nombre(),lista_autor.get_apellidos()]
        self.Api_lista_autores.append(datos_nuevos)
    
    def extender_autores(self, nueva_lista):
        for i in nueva_lista:

            datos=[nueva_lista.get_nombre(),nueva_lista.get_apellidos()]

            lista=agregar(datos)

        def agregar(datos):
            lista=self.Api_lista_autores.extend(datos)
            return lista

    def mostrar_autores(self):
        print(self.Api_lista_autores)

        for i in range(len(self.Api_lista_autores)):
            print("imprime por posición")
            print(self.Api_lista_autores[i])

            for j in range(len(self.Api_lista_autores[i])):
                print("imprime la cantidad de hijas")
                print(self.Api_lista_autores[i][j])
#print(Type(obj_empleado))