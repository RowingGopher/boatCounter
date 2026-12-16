import csv

# Read CSV file
with open("regatta_schedule.csv") as fp:
    reader = csv.reader(fp, delimiter=",", quotechar='"')
    data_read = [row for row in reader]