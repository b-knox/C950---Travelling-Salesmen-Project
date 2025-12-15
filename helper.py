import csv
import datetime

distance_data = [] # List to contain the 2D Matrix of distances
address_data = [] # List to contain the addresses used in the distance table

def load_package_data(filename, hash_table):

    with open(filename) as csv_file:
        package_data = csv.reader(csv_file)

        # Identify rows that contain package data
        for row in package_data:

            # Check if the row is empty
            if not row:
                continue

            # Try to parse the package ID, if it fails it's the header row
            try:
                p_id = int(row[0])

                # If parsing is successful extract the data
                pkg_address = row[1]
                pkg_city = row[2]
                pkg_state = row[3]
                pkg_zip = row[4]
                pkg_deadline = row[5]
                pkg_weight = row[6]
                pkg_notes = row[7]
                pkg_status = "At Hub" # Default value of every package

                # O: Address, 1: City, 2: State, 3: Zip, 4: Deadline, 5: Weight, 6: Notes, 7: Status, 8: Delivery Time, 9: Departure Time, 10: Corrected Address
                import datetime
                pkg_data = [pkg_address, pkg_city, pkg_state, pkg_zip, pkg_deadline, pkg_weight, pkg_notes, pkg_status, datetime.timedelta, datetime.timedelta, '', '']

                # Insert the package into the hash table
                hash_table.insert(p_id, pkg_data)

            except ValueError:
                continue

def load_distance_data(filename):

    with open(filename) as csv_file:
        location_data = csv.reader(csv_file)

        # Add the raw data to a temporary list
        raw_data = list(location_data)

        # Strip out the header row and extract
        for row in raw_data[1:]:
            if not row: continue

            # Save the clean address and distance data
            address_data.append(row[0])
            distance_data.append(row[2:])

'''
        for row in location_data:

            # Append the entire row to the distance list
            distance_data.append(row)

            # Append only the Addresses to the address list
            address_data.append(row[1])
'''

def load_distance_between(address1, address2):

    dist = distance_data[address1][address2]

    # If an empty cell is encountered flip the coordinates
    if dist == '':
        dist = distance_data[address2][address1]

    return float(dist)

def get_address(address_string):

    # Search for a match to the address string and return the index when found
    for i, address in enumerate(address_data):

        if address_string in address:
            return i

    return -1

def check_package_at_time(package_id, user_time, package_hash_table):

    package = package_hash_table.lookup(package_id)

    # Get the departure and delivery time
    delivery_time = package[8]
    departure_time = package[9]
    delayed_pkg = [6, 25, 28, 32]
    flight_arrival = datetime.timedelta(hours=9, minutes=5)

    if package_id == 9:

        if user_time < datetime.timedelta(hours=10, minutes=20):

            package[0] = "300 State St"
            package[3] = '84103'

        else:

            package[0] = '410 S State St'
            package[3] = '84111'

    # Logic to peer into the crystal ball and determine status at a specific time
    if package_id in delayed_pkg and user_time < flight_arrival:
        package[7] = 'Delayed'
    elif departure_time is None or departure_time == "":
        package[7] = 'At Hub'
    elif user_time < departure_time:
        package[7] = 'At Hub'
    elif user_time < delivery_time:
        package[7] = 'Out for Delivery'
    else:
        package[7] = f'Delivered at {delivery_time}'

    return package