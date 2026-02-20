from Libro_modelo import Libro_modelo
from Autor_modelo import Autor
from Libro_base_datos import base_datos_libro
from api_Autor import Api_lista_autores

obj_api_autores= Api_lista_autores()
obj_libro_bd= base_datos_libro()

obj_autor= Autor("Edgar","Garcia","l","a")
obj_autor2= Autor("Juan","Perez","m","b")
obj_autor3= Autor("petro","petrou","80","venezolano")
obj_autor4= Autor("maria","gonzalez","90","colombiana")

lista_pi=[obj_autor3,obj_autor4]

obj_libro1= Libro_modelo("n","e","g") #hacemos instancia de los objetos 
obj_libro2= Libro_modelo("r","o","s")
obj_libro3= Libro_modelo("h","p","t")

obj_libro_bd.guardar_libro(obj_libro1)
obj_libro_bd.guardar_libro(obj_libro2)
obj_libro_bd.guardar_libro(obj_libro3)

obj_api_autores.guardar_autor(obj_autor)
obj_api_autores.guardar_autor(obj_autor2)

obj_api_autores.extender_autores(lista_pi)
#obj_api_autores.extender_autores(obj_autor)
#obj_api_autores.extender_autores(obj_autor2)
obj_libro_bd.mostrar_libros()
obj_api_autores.mostrar_autores()
obj_libro_bd.ver_array()
#autores
#libro
#api_autores
#base_datos_libro
#main
