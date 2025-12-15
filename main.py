# Author: Brandon Knox, Student ID: 001075389

from hashtable import HashTable
from truck import Truck
from helper import *
import datetime

# Create the Hash Table globally
package_hash_table = HashTable()

def execute_route(truck):

    # Create a list for packages that haven't been delivered
    undelivered_packages = []

    # Load the list with the packages on the truck
    for package_id in truck.load:

        loaded_packages = package_hash_table.lookup(package_id)
        undelivered_packages.append(loaded_packages)
        loaded_packages[9] = truck.depart_time  # Update departure time when truck leaves



    # Clear the truck's internal list
    # truck.load.clear()

    # Run the delivery simulation for every package on the truck
    while len(undelivered_packages) > 0:
        next_address = 9999
        next_package = None


        # Nearest Neighbor Algorithm
        for packages in undelivered_packages:

            try:

                # Get the index of the current location and package address
                current_location = get_address(truck.address)
                package_address = packages[0]
                next_location = get_address(package_address)

                # Calculate distance between current location and potential next stop
                dist = load_distance_between(current_location, next_location)

                # If this location is closer than the current next location, set it as the next location
                if dist < next_address:
                    next_address = dist
                    next_package = packages

            except ValueError:
                pass

        # Add the miles of the next address to the total
        truck.mileage += next_address

        # Update the current location of the truck
        truck.address = next_package[0]

        # Update the simulation time
        truck.time += datetime.timedelta(hours = next_address / truck.speed)

        # Update the package with the delivery time and status
        next_package[7] = f'Delivered at {truck.time}'           # Index 7 = Status
        next_package[8] = truck.time            # Index 8 = Delivery Time
        next_package[9] = truck.depart_time    # Index 9 = Time departed the Hub

        # Remove the package from the undelivered packages list
        undelivered_packages.remove(next_package)

    # Return to the Hub

    final_location = get_address(truck.address)
    hub_index = 0
    dist_from_hub = load_distance_between(final_location, hub_index)

    truck.mileage += dist_from_hub
    truck.time += datetime.timedelta(hours = dist_from_hub / truck.speed)
    truck.address = '4001 South 700 East'   # Hub address

    print(f'Truck returned to Hub at {truck.time}')

# --Main Execution Block--

if __name__ == "__main__":

    # Load packages
    load_package_data("data/packages.csv", package_hash_table)

    # Load distance data
    load_distance_data("data/distances.csv")

    '''
    # Validate data is loading as expected
    print("ROW 0 IS: ", distance_data[0])
    print("ROW 1 IS: ", distance_data[1])
    print(f"Look up Package 1: {package_hash_table.lookup(1)}")
    print(f"Total packages loaded: {package_hash_table.size}")
    print(f"Distance between Hub (0) and 1060 Dalton (1): {load_distance_between(0, 1)} ")
    '''

    # Initialize trucks
    truck1 = Truck(16,18,None,0.0,"4001 South 700 East", datetime.timedelta(hours=9, minutes=5))

    truck2 = Truck(16, 18, None, 0.0, "4001 South 700 East", datetime.timedelta(hours=8))

    truck3 = Truck(16, 18, None, 0.0, "4001 South 700 East", datetime.timedelta(hours=10, minutes=20))

    # Manually load the trucks
    truck1.load = [2, 4, 6, 25, 28, 29, 30, 31, 32, 34, 37, 40]
    truck2.load = [1, 3, 5, 13, 14, 15, 16, 18, 19, 20, 36, 38]
    truck3.load = [7, 8, 9, 10, 11, 12, 17, 21, 22, 23, 24, 26, 27, 33, 35, 39]


    print('Truck 1 starting route.')
    execute_route(truck1)
    print(f'Truck 1 Route Completed at: {truck1.time} | Route Mileage: {truck1.mileage}')

    print('Truck 2 starting route.')
    execute_route(truck2)
    print(f'Truck 2 Route Completed at : {truck2.time} | Route Mileage: {truck2.mileage}')

    # Handle the mis-addressed package before allowing the 3rd truck to leave the hub
    corrected_package = package_hash_table.lookup(9)
    corrected_package[10] = '410 S State St'
    corrected_package[3] = '84111'  # Update zipcode
    print('Address for Package 9 updated at 10:20 AM.')

    # Dispatch Truck 3 after the address correction comes in (10:20) or when a driver returns, whichever is later
    package_correction = datetime.timedelta(hours = 10, minutes = 20)
    truck3_start_time = max(truck1.time, truck2.time, package_correction)

    # Update the truck's clock with the new start time
    truck3.depart_time = truck3_start_time
    truck3.time = truck3_start_time


    print('Truck 3 Starting Route.')
    execute_route(truck3)
    print(f'Truck 3 Route Completed at : {truck3.time} | Route Mileage: {truck3.mileage}')


    total_mileage = truck1.mileage + truck2.mileage + truck3.mileage



    # Create a simple UI
    print('\n------------------------------------------')
    print('----------WGUPS Routing Project-----------')
    print(f'------Total Mileage Completed: {total_mileage:.1f} ------')
    print('------------------------------------------')

    while True:
        print('\nOption Menu:')
        print('1) View status of all packages and total mileage of delivery routes.')
        print('2) View the status of a single package at a certain time.')
        print('3) View status of all packages at a certain time.')
        print('4) Exit')

        # Get User selection
        selection = input('Select option: ')

        if selection == '4':

            print('Closing program.')
            exit()

        elif selection == '1':

            print(f'\nFinal Report | Total Mileage: {total_mileage:.1f}')
            print(f'{'ID':<5}{'Address':<40} {'City':<20} {'Zip':<10} {'Weight':<10} {'Deadline':<15} {'Status':<20}')
            print('-' * 110)

            for pkg_id in range(1, 41):

                package = package_hash_table.lookup(pkg_id)
                print(f"{package_hash_table.table.index(package) if False else pkg_id:<5} {package[0]:<40} {package[1]:<20} {package[3]:<10} {package[5]:<10} {package[4]:<15} {package[7]:<20}")

        elif selection == '2':

            try:

                # Get time from user
                user_time = input('Enter a time (HH:MM): ')
                (h, m) = map(int, user_time.split(':'))
                user_time = datetime.timedelta(hours=h, minutes=m)

                # Get package ID from user
                pkg_id = int(input('Enter Package ID (1-40): '))
                package = package_hash_table.lookup(pkg_id)

                # Get package details
                pkg_details = check_package_at_time(pkg_id, user_time, package_hash_table)

                '''
                # Logic to handle display of incorrect address depending on user time before/after it was changed
                if pkg_id == 9:

                    if user_time < datetime.timedelta(hours=10, minutes=20):

                        package[0] = "300 State St"
                        package[3] = '84103'

                    else:

                        package[0] = '410 S State St'
                        package[3] = '84111'
                '''

                # Output result
                print(f'{'ID':<5} {'Address':<40} {'City':<20} {'Zip':<10} {'Weight':<10} {'Deadline':<15} {'Status':<20}')
                print('-' * 110)
                print(f"{pkg_id:<5} {package[0]:<40} {package[1]:<20} {package[3]:<10} {package[5]:<10} {package[4]:<15} {package[7]:<20}")

            except ValueError:
                print('Invalid input. Please use HH:MM:SS for time and integers for ID.')

        elif selection == '3':

            try:

                # Get time from user
                user_time = input('Enter a time (HH:MM): ')
                (h, m) = map(int, user_time.split(':'))
                user_time = datetime.timedelta(hours=h, minutes=m)

                print(f'\nStatus Report at {user_time}')
                print(f'{'ID':<5} {'Address':<40} {'City':<20} {'Zip':<10} {'Weight':<10} {'Deadline':<15} {'Status':<20} {'Truck':<10}')
                print('-' * 110)

                # Loop through packages
                for pkg_id in range(1, 41):

                    package = package_hash_table.lookup(pkg_id)
                    status = check_package_at_time(pkg_id, user_time, package_hash_table)

                    if pkg_id in truck1.load:
                        truck_num = '1'
                    elif pkg_id in truck2.load:
                        truck_num = '2'
                    else:
                        truck_num = '3'

                    # Call helper function to get details

                    '''
                    address_display = package[0]
                    zip_display = package[3]
                    
                    
                    # Logic to handle display of incorrect address depending on user time before/after it was changed
                    if pkg_id == 9:

                        if user_time < datetime.timedelta(hours=10, minutes=20):

                            address_display = "300 State St"
                            zip_display = '84103'

                        else:

                            address_display = '410 S State St'
                            zip_display = '84111'
                    '''

                    print(f"{pkg_id:<5} {package[0]:<40} {package[1]:<20} {package[3]:<10} {package[5]:<10} {package[4]:<15} {package[7]:<20} {truck_num:<10}")

            except ValueError:
                print('Invalid time format. Please use HH:MM.')