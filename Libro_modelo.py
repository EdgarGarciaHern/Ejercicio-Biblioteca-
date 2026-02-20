class Libro_modelo:
    def __init__ (self,fecha,tema,hoja):
        self.fecha=fecha
        self.tema=tema
        self.hoja=hoja
    
    def get_tematica(self): #mostrar datos
        return self.tema
    
    def get_fecha(self):
        return self.fecha
    
    def get_hojas(self):
        return self.hoja
    
    def set_tematica(self, dato_tema): #obter nuevos datos
        self.tema= dato_tema
    
    def set_fecha(self, dato_fecha):
        self.fecha= dato_fecha
    
    def set_hoja(self, dato_hoja):
        self.hoja=dato_hoja
    