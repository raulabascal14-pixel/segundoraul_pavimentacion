from clases.herencia1.maquinarias import MaquinariaVial

class Pavimentadora(MaquinariaVial):
    def __init__(self, nombre, identificador, peso, estado,anchopavimentacion):
        super().__init__(nombre, identificador, peso, estado)
        
        self.anchopavimentacion = anchopavimentacion
        
    def __str__(self):
        return super().__str__() + " " + str(self.anchopavimentacion)
    
    #Método
    def pavimentar(self):
        print("La Maquina esta Pavimentando la carretera")
        
        
    