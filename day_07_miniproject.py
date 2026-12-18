#making a mini project using all the revision.
G = 6.67e-11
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

"""def surface_gravity(M,R):
    g = (G*M)/(R**2)
    return g

earth_mass = planets["earth"]["mass"]
earth_radius = planets["earth"]["radius"]
answer= surface_gravity(earth_mass,earth_radius)
print("earth surface gravity:",answer)

mars_mass = planets["mars"]["mass"]
mars_radius = planets["mars"]["radius"]
answer2 = surface_gravity(mars_mass,mars_radius)
print("surface gravity of mars is:",answer2)"""

"""def escape_velocity(M,R):
    ve = ((2*G*M)/R)**0.5
    return ve

highest_velocity = 0
fastest_planet = ""

for name, data in planets.items():
    M= data["mass"]
    R= data["radius"]
    ve= escape_velocity(M,R)
    ve= ve/1000
    if ve > highest_velocity:
     highest_velocity= ve
     fastest_planet= name
     print("planet with highest escapevelociy:",fastest_planet)
     print("highest-escape velocity",round(highest_velocity,2),"km/s")"""

"""def orbital_velocity(M,R):
    vo = (G*M/r)**0.5
    return vo

for name, data in planets.items():
    M= data['mass']
    R= data["radius"]
    r= R*2
    vo= orbital_velocity(M,R)
    vo= vo/1000
    print(name,":",round(vo,2),"km/s")"""

def gravitational_force(M,m,r):
    F = (G*M*m)/(r**2)
    return F

earth_mass = planets["earth"]["mass"]
earth_radius= planets["earth"]["radius"]
satellite_mass = 1000
r = 2* earth_radius
force = gravitational_force(earth_mass,satellite_mass,r)
print("gravitational force on satellite is:",round(force,2),"N")

mars_mass = planets["mars"]["mass"]
mars_radius = planets["mars"]["radius"]
w = 2 * mars_radius
fore = gravitational_force(mars_mass,satellite_mass,w)
print("gravitational force on satellite due to mars is:",round(fore,2),"N")