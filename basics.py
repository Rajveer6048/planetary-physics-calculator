# to calculate escape velocity using define function
import math
def escape_velocity(M,R):
    G = 60674e-11
    v = math.sqrt((2*G*M)/R)
    return v
mass = float(input("GIVE THE VALUE MASS OF PLANET-"))
radius = float(input('GIVE THE RADIUS OF THE PLANET-'))
velocity = escape_velocity(mass, radius)
print("ESCAPE VELOCITY IS-",velocity)