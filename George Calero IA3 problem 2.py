# Finds the fastest shuttle route

route = 1
fastest_time = None
fastest_route = 0

while True:
    #get the distance
    miles = -1
    while miles <= 0:
        miles = float(input(f"Enter route {route} distance (miles): "))
        if miles <= 0:
            print("Invalid input, Distance must be positive.")
    #get the speed
    speed = -1
    while speed <= 0:
        speed = float(input(f"Enter route {route} speed (miles/hour): "))
        if speed <= 0:
            print("Invalid input, Speed must be positive.")

    time = (miles / speed) * 60
    print(f"Time for route {route}: {round(time, 1)} minutes")

    if fastest_time is None or time < fastest_time:
        fastest_time = time
        fastest_route = route

    more = input("More routes? (y/n): ")
    if more != "y":
        break

    route += 1

print(f"Route {fastest_route} is fastest; {round(fastest_time)} minutes")