from clases.herencia2.pavimentadoras import Pavimentadora
from clases.herencia2.rodillos import RodilloCompactador

def main():
    #Crear el objeto de la clase
    pv = Pavimentadora ("Pavimentadora", "MV001","15,000 kg","Activa", 3.5)
    #Imprimir el objeto
    print(pv)
    #Llamada a los métodos funcionales de la clase que hereda 
    pv.iniciar()
    pv.detener()
    pv.mostrarinformacion()
    pv.pavimentar()
    
    
    #Crear objeto de la clase
    rod = RodilloCompactador ("Rodillo Compactador", "MV002", "12,500 kg", "NO Activa", "Compactador" )
    #Imprimir el objeto
    print(rod)
    rod.iniciar()
    rod.detener()
    rod.mostrarinformacion()
    rod.compactar()
    
if __name__ == "__main__":
    main()