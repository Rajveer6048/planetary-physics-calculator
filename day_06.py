#creating code to caluclate escape velocity for several planets
"""import math
G = 6.67430e-11
masses = [5.97e24, 6.41e23, 1.898e27]
radii = [6.37e6, 3.389e6,6.99e7]
names = ["earth", "mars", "jupiter"]
for l  in range(len(names)):
    v= math.sqrt(2*G*masses[l]/radii[l])
 print(names[l],":", round(v/1000),2,"km/s") """
#creating dictionaries
"""earth = {
    "mass": 5.972e24,
    "radius": 6.37e6,
    "escape_velocity": 11186}
earth["gravity"] = 9.81
for key, value in earth.items():
    print(key,":",value) #this shows value one by one by giving colon."""
#creating own small planetary database.
"""import math
G = 6067e-11
planets = {
    "earth": {
        "mass": 5.97e24 ,
        "radius": 6.37e6 
    }, 
    "mars": {
        "mass": 6.41e23,
        "radius": 3.38e6
    },
    "jupiter":{
        "mass": 1.89e27,
        "radius":6.99e7
        },
        "venus":{
            "mass":3.522e29,
            "radius": 5.663e8
        }
}
for name, key in planets.items():
    M= key["mass"]
    R = key["radius"]

    velocity = math.sqrt(2*G*M/R)
    print("planet:", name)
    print("mass:",M)
    print("radius:", R)
    print("escape_velocity:", round(velocity/1000),"km/s")
    print("---------------------------")"""
#calculating escape velocity using database and showing which has highest value.
import math
G= 6.67e-11
planets ={
    "earth":{
        "mass": 6.67e24,
        "radius":6.37e6
    },
    "mars":{
        "mass":6.41e23,
        "radius": 3.38e6
    },
    "jupiter":{
        "mass": 1.89e27,
        "radius":6.99e7
        },
        "venus":{
            "mass":3.522e29,
            "radius": 5.663e8
        }    
}
highest_velocity = 0
fastest_planet = ""

for name, data in planets.items():
    M = data["mass"]
    R = data["radius"]
    velocity= math.sqrt((2*G*M)/R)
    velocity = velocity/1000
    print(name,":",round(velocity,2),"km/s")
    if velocity > highest_velocity:
        highest_velocity = velocity
        fastest_planet= name
print("------------------")
print("highest escape velocity:",fastest_planet)
print("velocity:", round(highest_velocity,2),"km/s")

