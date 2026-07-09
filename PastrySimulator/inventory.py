# ---------------------------------
# PIN CLASS
# ---------------------------------

class Pin:

    def __init__(
        self,
        pin_id,
        pastry_type,
        origin,
        production_time,
        rest_time=15
    ):

        # Identification
        self.pin_id = pin_id

        # Puff / Crust
        self.pastry_type = pastry_type

        # Laminator that produced the pin
        self.origin = origin

        # Minute when production finished
        self.production_time = production_time

        # Required resting time
        self.rest_time = rest_time

        # Minute when the pin becomes available
        self.available_time = production_time + rest_time

        # Current status
        self.status = "Resting"

    # ---------------------------------
    # Update pin status
    # ---------------------------------

    def update(self, current_time):

        if current_time >= self.available_time:
            self.status = "Available"

    # ---------------------------------
    # Print pin information
    # ---------------------------------

    def __str__(self):

        return (
            f"Pin {self.pin_id} | "
            f"{self.pastry_type} | "
            f"{self.status}"
        )


# ---------------------------------
# BUFFER CLASS
# ---------------------------------

class Buffer:

    def __init__(self, capacity):

        self.capacity = capacity
        self.pins = []

    # ---------------------------------
    # Add a pin to the buffer
    # ---------------------------------

    def add_pin(self, pin):

        if len(self.pins) < self.capacity:

            self.pins.append(pin)
            return True

        return False

    # ---------------------------------
    # Remove a specific pin
    # ---------------------------------

    def remove_pin(self, pin):

        if pin in self.pins:

            self.pins.remove(pin)
            return True

        return False

    # ---------------------------------
    # Update every pin in the buffer
    # ---------------------------------

    def update(self, current_time):

        for pin in self.pins:
            pin.update(current_time)

    # ---------------------------------
    # Return all available pins
    # ---------------------------------

    def available_pins(self):

        return [
            pin
            for pin in self.pins
            if pin.status == "Available"
        ]

    # ---------------------------------
    # Return available pins of one pastry type
    # ---------------------------------

    def available_by_type(self, pastry_type):

        return [

            pin

            for pin in self.pins

            if pin.status == "Available"
            and pin.pastry_type == pastry_type

        ]

    # ---------------------------------
    # Print Buffer information
    # ---------------------------------
    def __str__(self):

        if len(self.pins) == 0:
            return "Buffer: Empty"

        details = []

        for pin in self.pins:
            details.append(
                f"Pin {pin.pin_id} - {pin.pastry_type} - {pin.status}"
            )

        return (
            f"Buffer: {len(self.pins)}/{self.capacity} pins\n"
            + "\n".join(details)
        )