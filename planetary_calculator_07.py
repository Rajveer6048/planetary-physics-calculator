#mini project 
import math
G=6.6743e-11
planets = {
    "earth":{
        "mass":5.97e24,
        "radius":6.37e6
    },
    "mars":{
        "mass":6.47e23,
        "radius":3.38e6
    },
    "jupiter":{
        "mass":1.89e27,
        "radius":6.99e7
    },
    "venus":{
        "mass": 4.87e24,
        "radius":6.05e6
    }
}
def surface_gravity(M,R):
    return G*M/R**2
def escape_velocity(M,R):
    return math.sqrt(2*G*M/R)
def orbital_velocity(M,r):
    return math.sqrt(G*M/r)
def gravitational_force(M,m,r):
    return G*M*m/r**2

satellite_mass =1000

highest_escape=0
fastest_planet= ""

highest_gravity=0
strongest_gravity_planet=""

for name, data in planets.items():
    M=data["mass"]
    R= data["radius"]
    r = R*2
    g= surface_gravity(M,R)
    ve = escape_velocity(M,R)
    vo = orbital_velocity(M,r)
    F = gravitational_force(M,satellite_mass,r)

    print("planet:",name)
    print("surface gravity:",round(g,2),"m/s^2")
    print("escape velocity:",round(ve,2),"KM/S")
    print("orbital velocity:",round(vo,2),"KM/S")
    print("gravitational_force", round(F,2),"N")

    if ve > highest_escape:
        highest_escape= ve
        fastest_planet= name

    if g > highest_gravity:
        highest_gravity = g
        strongest_gravity_planet = name

print("---------final result-----------")
print("highest escape velocity:", fastest_planet)

print("velocity:",round(highest_escape/1000,2),"KM/S")

print("highest surface gravity:",strongest_gravity_planet)
print("gravity:", round(highest_gravity,2),"m/s^2")