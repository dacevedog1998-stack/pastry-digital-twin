# ---------------------------------
# CONSUMER CLASS
# ---------------------------------

class Consumer:

    def __init__(self, name, requirements):

        self.name = name
        self.requirements = requirements

        # Current line status
        self.status = "Idle"


    # ---------------------------------
    # CHECK IF CONSUMER HAS ALL REQUIRED
    # PASTRY AVAILABLE
    # ---------------------------------

    def can_consume(self, buffer):

        for pastry in self.requirements.values():

            available = buffer.available_by_type(pastry)

            if len(available) == 0:
                return False

        return True


    # ---------------------------------
    # CONSUME REQUIRED PINS
    # ---------------------------------

    def consume(self, buffer):

        consumed_pins = []


        for pastry in self.requirements.values():

            available = buffer.available_by_type(pastry)


            if available:

                # Take the oldest available pin
                pin = available[0]

                # Remove from buffer
                buffer.remove_pin(pin)

                # Store consumed pin
                consumed_pins.append(pin)


        return consumed_pins


    # ---------------------------------
    # DISPLAY INFORMATION
    # ---------------------------------

    def __str__(self):

        return (
            f"{self.name} - "
            f"Status: {self.status}"
        )