# ---------------------------------
# CLOCK CLASS
# ---------------------------------

class Clock:

    def __init__(self, start_time=0):

        # Time in minutes from the start of the simulation
        self.current_time = start_time

    # ---------------------------------
    # Advance one minute
    # ---------------------------------

    def tick(self):

        self.current_time += 1

    # ---------------------------------
    # Return time as HH:MM
    # ---------------------------------

    def get_time(self):

        hours = 6 + (self.current_time // 60)
        minutes = self.current_time % 60

        return f"{hours:02}:{minutes:02}"

    # ---------------------------------
    # Reset clock
    # ---------------------------------

    def reset(self):

        self.current_time = 0