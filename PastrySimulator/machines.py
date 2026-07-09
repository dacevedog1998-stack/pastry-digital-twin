# ---------------------------------
# CREANDO CLASES 
# ---------------------------------
class Laminator:

    def __init__(self, name, products):
        self.name = name
        self.products = products
        self.status = "Idle"


    def produce(self, pastry_type):

        if pastry_type in self.products:
            return True
        
        return False