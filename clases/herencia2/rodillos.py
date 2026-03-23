from clases.herencia1.maquinarias import MaquinariaVial

class RodilloCompactador(MaquinariaVial):
    def __init__(self, nombre, identificador, peso, estado, tiporodillo):
        super().__init__(nombre, identificador, peso, estado)
        
        self.tiporodillo = tiporodillo
        
    def __str__(self):
        return super().__str__() + " " + self.tiporodillo
    
    #Método
     
    def compactar(self):
        print("El rodillo esta compactando la carretera")