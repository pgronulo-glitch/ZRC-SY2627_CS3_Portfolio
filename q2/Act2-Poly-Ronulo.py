# a. What is duck typing, as explained in the video?
# Duck typing is a concept in Python where an object's behavior matters more than its class or type. If an object has the required method, it can be used regardless of its class.

# b. What did the Car class need to have so it could work inside the same loop as Dog and Cat, even if it does not inherit from the Animal class?
# The Car class needs to have the same method, move(), as Dog and Cat so it can work in the same loop.


class Car:
    def move(self):
        print("The car drives on the road.")


class Boat:
    def move(self):
        print("The boat sails on water.")


class Drone:
    def move(self):
        print("The drone flies in the sky.")


def start_trip(vehicle):
    vehicle.move()


car = Car()
boat = Boat()
drone = Drone()

start_trip(car)
start_trip(boat)
start_trip(drone)

# 3. How does the code in 2.2 demonstrate polymorphism?
# The code demonstrates polymorphism because different classes use the same move() method but perform different actions. Each object responds differently when the start_trip() function calls its method.