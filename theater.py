# New Year's Eve Movie Marathon
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
#
# My plan:
# 1) Write the open seats function using by looping through the chart and returning a list of positions of seats marked "O"
# 2) Write the all_spots function by finding the consecutively empty seats and looping through those seats to find the consecutive groups of seats for the specified size of party
from data import CHART, EVENTS, SHOWS


# -------- Level 1 --------
# Every open seat, as a list of (row, seat).
def open_seats(chart):
    openSeats = []

    for row in range(len(chart)):
        for column in range(len(chart[0])):
            if chart[row][column] == "O":
                openSeats.append([row + 1, column + 1])

    return openSeats


# -------- Level 2 --------
# Every way to seat `size` people side by side in one row.
# Each way is a list of (row, seat).
def all_spots(chart, size):
    spots = []

    temp = None

    for row in range(len(chart)):
        for column in range(len(chart[0])):
            if chart[row][column] == "O":
                if temp == None:
                    temp = [(row + 1, column + 1)]
                else:
                    temp.append((row + 1, column + 1))
            if chart[row][column] == "X" or column == len(chart[0]) - 1:
                if temp != None and len(temp) >= size:
                    for i in range(len(temp) - size + 1):
                        spots.append(temp[i:i + size])
                temp = None

    return spots


# -------- Level 3 --------
# The (row, seat) of the leftmost seat of the best spot, or None.
# The README has the space rule, the distance rule and the tie rules.
def best_spot(chart, size):
    return None


# -------- Level 4 --------
# Run a night of bookings and cancellations.
# Returns (final_chart, seated, waitlist).
def run_night(chart, events):
    return None


# -------- Level 5 --------
# One spot per show for a group that stays all night, with the fewest moves.
def marathon_plan(shows, size):
    return None


if __name__ == "__main__":
    # Try your functions here.
    print(all_spots(CHART, 2))
