# pastry_model.py



class Laminator:


    def __init__(self, name, products):


        self.name = name

        self.products = products

        self.status = "Idle"




    def start(self, pastry_type):


        if pastry_type in self.products:


            self.status = (
                f"Producing {pastry_type}"
            )


            return True


        else:


            self.status = (
                "Unavailable"
            )


            return False