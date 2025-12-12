class Truck:
    def __init__(self, capacity, speed, load, mileage, address, depart_time):
        self.capacity = capacity        # 16 packages
        self.speed = speed              # 18 MPH
        self.load = load                # IDs of the packages on the truck
        self.mileage = mileage          # Total miles driven
        self.address = address          # Current location of the truck, begins at Hub
        self.depart_time = depart_time  # timedelta
        self.time = depart_time         # Time tracking

    @property
    def __str__(self):
        return f"Time: {self.time}, Mileage: {self.mileage}, Location: {self.address}, Load: {self.load}"
