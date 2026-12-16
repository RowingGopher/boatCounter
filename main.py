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

for boatClass in allowedBoatClasses:

    races = []
    for i in range(numRaces):
        if boatClasses[i] == boatClass:
            inServiceTime = digToTotalMinutes(raceTimes[i])
            start = inServiceTime - (boatTime / 2)
            end = inServiceTime - (boatTime / 2)
            races.append([start,end])

    races.sort()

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
