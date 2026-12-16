CSCI 4041

Assignment: Coding Problem 2

Project Name: Regatta Boat Counter

Description: Given a CSV file with regatta data for a specific team, the algorithm outputs the total number of boats per boat class (sweep only) and the overall total used.

Method: Using a greedy approach, the algorithm starts by iterating through specific boat classes (for example, just 8+ races). It uses an array to store each race's start and end times and checks whether any boats are available by comparing them to an array that stores the end times of boats already considered. If a boat's start time is greater than any of the times in the already considered boats, that boat's end time replaces the earliest one. If no times are less than the start time of a race, then that end time is appended to the end times array. After all boats in that class are considered, the array length shows how many boats are needed for that class. After doing that for every class, the total number of boats is tallied, and the data is sent to the user.

<img width="421" height="279" alt="image" src="https://github.com/user-attachments/assets/f93c1f67-bcc0-44a4-98ec-1117a3a00778" />

Figure 1: Example CSV Input File.

Intake: This algorithm takes a single CSV file with the race title, boat class, and race time. Figure 1 shows the correct orientation and keywords to use.


<img width="243" height="159" alt="image" src="https://github.com/user-attachments/assets/72b3a68e-3276-4994-9391-682c14b6df44" />

Figure 2: Example Successful Terminal Output

<img width="304" height="71" alt="image" src="https://github.com/user-attachments/assets/c734dc81-6f84-4e3d-9f67-aad65a241ee3" />

Figure 3: Example Error Terminal Output

Output: As shown in Figure 2, the final output shows the number of boats needed and the total for each boat class. Figure 3 shows the error message if the given CSV is incompatible; in this case, the file includes scull boat-class races as well as sweep. Currently, only one check/filter is applied, but more can be added; for example, cases where the time entered in the CSV was not in digital clock format. Lastly, the race name was not used but could be added in the future to show which shell should go to which race.
