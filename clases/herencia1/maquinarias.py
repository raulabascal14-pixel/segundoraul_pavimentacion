class MaquinariaVial(object):
    def __init__(self,nombre,identificador,peso,estado):
        self.nombre = nombre
        self.identificador = identificador
        self.peso = peso
        self.estado = estado
        
    def __str__(self):
        return self.nombre + " " + self.identificador + " " + self.peso + " " + self.estado
    
    #Método
    def iniciar(self):
        print("Iniciando")
    def detener(self):
        print("Deteniendo")
    def mostrarinformacion(self):
        print("Mostrando la información")