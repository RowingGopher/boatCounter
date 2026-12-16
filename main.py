import csv

# Read CSV file
with open("regatta_schedule.csv") as fp:
    reader = csv.reader(fp, delimiter=",", quotechar='"')
    data_read = [row for row in reader]

# Generates the arrays used for what races are occurring, boat classes used, and the
# times being raced at.
rows = data_read[1:]
raceNames = []
for row in rows:
    raceNames.append(row[0])

boatClasses = []
for row in rows:
    boatClasses.append(row[1])

raceTimes = []
for row in rows:
    raceTimes.append(row[2])

numRaces = len(rows)

# Sets the allowed boat classes and ends the program if the CSV includes more.
allowedBoatClasses = ["8+", "4+", "4-", "2+", "2-"]
for boats in boatClasses:
    if boats not in allowedBoatClasses:
        print("Only sweep boat classes are allowed.")
        exit()


# Time the boat is out of service (in use). This is a combination of an hour before the
# race and an hour to race and get back to the dock.
boatTime = 120

# Turns the inputted digital time from the CSV to total minutes.
def digToTotalMinutes(time):
    splitTime = time.split(":")
    return int(splitTime[0]) * 60 + int(splitTime[1])

totalBoats = 0

print("Boats needed for the regatta:")

# For each class, the algorithm checks if a boat has no conflicts with another boat.
# This means that the time they start is equal to or past the end time of the other
# boats of the same class. If there is, then that boats end is time exchanged with that
# the other boats time in the array. If there is no boat, that boats end time is
# appended onto the array that tracks return times. At the end of checking every race of
# that boat class, the length of the array is taken and messages the user through the
# terminal on the total boats needed.
for boatClass in allowedBoatClasses:

    # Generates an array that contains each boat in the class that is being looked at's
    # start and end time.
    races = []
    for i in range(numRaces):
        if boatClasses[i] == boatClass:
            inServiceTime = digToTotalMinutes(raceTimes[i])
            start = inServiceTime - (boatTime / 2)
            end = inServiceTime + (boatTime / 2)
            races.append([start,end])

    races.sort()

    # Appends a boat onto the boatFreeAt array if there is no boat available, or it is
    # the first to be investigated.
    boatFreeAt = []
    for race in races:
        start = race[0]
        end = race[1]

        availableBoat = -1
        for i in range(len(boatFreeAt)):
            if boatFreeAt[i] <= start:
                availableBoat = i
                break

        if availableBoat != -1:
            boatFreeAt[availableBoat] = end
        else:
            boatFreeAt.append(end)

    print(f"{boatClass}: {len(boatFreeAt)}")
    totalBoats += len(boatFreeAt)

print(f"Total: {totalBoats}")
