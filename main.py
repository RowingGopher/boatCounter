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

# Time the boat is out of service (in use). This is a combination of an hour before the
# race and an hour to race and get back to the dock.
boatTime = 120

# Turns the inputted digital time from the CSV to total minutes.
def digToTotalMinutes(time):
    splitTime = time.split(":")
    return int(splitTime[0]) * 60 + int(splitTime[1])
