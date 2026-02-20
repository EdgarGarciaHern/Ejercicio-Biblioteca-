class base_datos_libro:
    def __init__(self):
        self.base_datos_libro= []
    
    def guardar_libro(self, obj_libro):
        self.base_datos_libro.append(obj_libro)
       
    def extender_libros(self, nueva_lista):
        self.base_datos_libro.extend(nueva_lista)
    
    def insertar_libro(self, posicion, obj_libro):
        self.base_datos_libro.insert(posicion, obj_libro)

    def remover_libro(self, obj_libro):
        self.base_datos_libro.remove(obj_libro)
    
    def eliminar_libro_por_indice(self, indice):
        self.base_datos_libro.pop(indice)

    def buscar_libro(self, nombre_libro):
        self.base_datos_libro.index(nombre_libro)
    
    def contar_libros(self, valor):
        self.base_datos_libro.count(valor)
    #La lista ya existe no debe de tener parametros 
    def ordenar_libros(self):
        self.base_datos_libro.sort()
    
    def invetir_libros(self):
        self.base_datos_libro.reverse()
    
    def ver_array(self):
        print(self.base_datos_libro)
    
    def mostrar_libros(self):
        for i in range(len(self.base_datos_libro)):
            tema=self.base_datos_libro[i].get_tematica()
            fecha=self.base_datos_libro[i].get_fecha()
            hoja=self.base_datos_libro[i].get_hojas()
            print(f"Tematica del libro: {tema} fecha libro: {fecha}, cantidad de hojas: {hoja}")