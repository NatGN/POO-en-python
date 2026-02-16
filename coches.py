

class Coche:
        def __init__(self):
              self.marca = "Nissan"
              self.modelo= "2026"
              self.color = "azul"
              self.velocidad = 0

# Metodos 
        def acelerar(self, velocidad):
               self.velocidad+=velocidad
        
        def frenar(self,velocidad):
               self.velocidad-=velocidad
               if self.velocidad<0:
                      self.velocidad=0

        def mostrar_info(self):
               print("Marca:",self.marca)
               print("Modelo: ",self.modelo)
               print("Color:",self.color)
               print("Velocidad actual km/h: ",self.velocidad)
               
            
             
    
    

