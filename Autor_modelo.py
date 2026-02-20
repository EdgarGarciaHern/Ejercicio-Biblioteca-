class Autor:
    def __init__(self,nombres,apellidos,nacimiento,nacionalidad):
        self.nombres= nombres
        self.apellidos= apellidos
        self.nacimiento= nacimiento
        self.nacionalidad= nacionalidad
        
    def get_nombre(self): #mostrar datos
        return self.nombres
    
    def get_apellidos(self):
        return self.apellidos
    
    def get_nacimiento(self):
        return self.nacimiento
    
    def get_nacionalidad(self):
        return self.nacionalidad

    def set_nombres( self, dato_nombre): #obter nuevos datos
        self.nombress= dato_nombre

    def set_apellidos(self,dato_apellidos):
        self.apellidos= dato_apellidos

    def set_nacimiento(self,dato_nacimiento):
        self.nacimiento= dato_nacimiento

    def set_nacionalidad(self,dato_nacionalidad):
        self.nacionalidad= dato_nacionalidad