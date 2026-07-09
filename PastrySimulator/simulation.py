from inventory import Pin, Buffer
from machines import Laminator
from consumers import Consumer
from clock import Clock


# ---------------------------------
# SIMULATION CLASS
# ---------------------------------

class Simulation:

    def __init__(self):

        # ---------------------------------
        # CREATE CLOCK
        # ---------------------------------

        self.clock = Clock()


        # ---------------------------------
        # CREATE BUFFER
        # ---------------------------------

        self.buffer = Buffer(20)


        # ---------------------------------
        # CREATE LAMINATORS
        # ---------------------------------

        self.laminators = [

            Laminator(
                "Laminator 1",
                ["Puff", "Crust"]
            ),

            Laminator(
                "Laminator 2",
                ["Puff"]
            )

        ]


        # ---------------------------------
        # CREATE CONSUMERS
        # ---------------------------------

        self.polyline = Consumer(
            "Polyline",
            {
                "Body": "Puff"
            }
        )


        self.simple_simon = Consumer(
            "Simple Simon",
            {
                "Top": "Puff",
                "Bottom": "Crust"
            }
        )


        self.consumers = [

            self.polyline,
            self.simple_simon

        ]


        # ---------------------------------
        # PIN COUNTER
        # ---------------------------------

        self.pin_counter = 0



    # ---------------------------------
    # CREATE PIN
    # ---------------------------------

    def create_pin(self, pastry_type, origin):

        self.pin_counter += 1


        pin = Pin(
            self.pin_counter,
            pastry_type,
            origin,
            self.clock.current_time
        )


        self.buffer.add_pin(pin)


        print(
            f"{self.clock.get_time()} - "
            f"{origin} produced "
            f"Pin {pin.pin_id} ({pastry_type})"
        )



    # ---------------------------------
    # RUN SIMULATION
    # ---------------------------------

    def start(self):

        print("==============================")
        print(" PASTRY SIMULATION STARTED ")
        print("==============================\n")


        # ---------------------------------
        # Initial production at 06:00
        # ---------------------------------

        self.create_pin(
            "Puff",
            "Laminator 2"
        )


        # ---------------------------------
        # Simulation loop
        # ---------------------------------

        for minute in range(20):


            # Advance clock
            self.clock.tick()


            # Update pin status
            self.buffer.update(
                self.clock.current_time
            )


            # ---------------------------------
            # Polyline consumption logic
            # ---------------------------------

            if self.polyline.can_consume(self.buffer):

                consumed = self.polyline.consume(
                    self.buffer
                )


                print(
                    f"{self.clock.get_time()} - "
                    f"Polyline consumed "
                    f"{len(consumed)} pin(s)"
                )


            # ---------------------------------
            # Display buffer status
            # ---------------------------------

            print(
                f"{self.clock.get_time()} | "
                f"{self.buffer}"
            )


        print("\nSimulation finished")