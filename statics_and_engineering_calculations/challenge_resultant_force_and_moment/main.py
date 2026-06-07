import math

def resultant_force_and_moment(forces, origin):
    # Write your code here
    sum_Fx = 0
    sum_Fy = 0
    net_moment = 0

    for mag, angle, x, y in forces:
        # Force components
        Fx = mag * math.cos(math.radians(angle))
        Fy = mag * math.sin(math.radians(angle))

        # Add to resultant force
        sum_Fx += Fx
        sum_Fy += Fy

        # Position vector relative to origin
        rx = x - origin[0]
        ry = y - origin[1]

        # Moment about origin
        net_moment += rx * Fy - ry * Fx

    # Resultant force magnitude and direction
        resultant_magnitude = math.sqrt(sum_Fx**2 + sum_Fy**2)

        if abs(resultant_magnitude) < 1e-10:
            resultant_magnitude = 0
            resultant_angle = 0
        else:
            resultant_angle = math.degrees(math.atan2(sum_Fy, sum_Fx))
           

    return ((resultant_magnitude, resultant_angle), net_moment)


forces = [
    (10, 0, 2, 3),
    (5, 90, 4, 1),
    (7, 180, 0, 0)
]
origin = (0, 0)
result = resultant_force_and_moment(forces, origin)
print(result)
