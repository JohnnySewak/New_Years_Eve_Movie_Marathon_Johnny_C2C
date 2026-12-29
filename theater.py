# New Year's Eve Movie Marathon
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
#
# My plan:
# 1) Write the open seats function using by looping through the chart and returning a list of positions of seats marked "O"
# 2) Write the all_spots function by finding the consecutively empty seats and looping through those seats to find the consecutive groups of seats for the specified size of party
# 3) Write the best_spot function by finding the consecutive seats with a one seat buffer, finding the ones who are the closest to the center, finding the farthest ones of those and then finally the leftmost one of those

from data import CHART, EVENTS, SHOWS

#Helper function for Level 3 to find the middle of a set of consecutive seats
def middle(spots):
    return (spots[0][1] + spots[len(spots) - 1][1]) / 2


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
    spots = all_spots(chart, size)
    newSpots = []


    for spot in spots:
        first = spot[0]
        last = spot[len(spot) - 1]

        if ((first[1] == 1 or chart[first[0] - 1][first[1] - 2] == "O")
            and (last[1] == len(chart[0]) or chart[last[0] - 1][last[1]] == "O")):
            newSpots.append(spot)

    rowMid = (len(chart[0]) + 1) / 2
    colMid = (len(chart) + 1) / 2
    dist = rowMid + colMid
    best = []

    for spot in newSpots:
        curDist = abs(middle(spot) - rowMid) + abs(spot[0][0] - colMid)

        if curDist < dist:
            dist = curDist
            best = [spot[0]]
        elif curDist == dist:
            best.append(spot[0])

    farthest = []
    dist = 0
    for spot in best:
        if spot[0] > dist:
            farthest = [spot]
            dist = spot[0]
        elif spot[0] == dist:
            farthest.append(spot)

    if len(farthest) == 0:
        return None

    return farthest[0]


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
    SMALL = ['OOOO', 'XOOX', 'OOOO', 'OXXO']
    print(best_spot(SMALL, 2))
