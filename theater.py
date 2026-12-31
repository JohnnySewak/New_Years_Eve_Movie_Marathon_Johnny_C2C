# New Year's Eve Movie Marathon
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
#
# My plan:
# 1) Write the open seats function using by looping through the chart and returning a list of positions of seats marked "O"
# 2) Write the all_spots function by finding the consecutively empty seats and looping through those seats to find the consecutive groups of seats for the specified size of party
# 3) Write the best_spot function by finding the consecutive seats with a one seat buffer, finding the ones who are the closest to the center, finding the farthest ones of those and then finally the leftmost one of those
# 4) Write the run_night function by going through the events, adding items to either the assigned dict or waitlist list, storing the sizes separately for easy formatting later, and when canceling an item in the assigned dict, checking if any of the waitlisted events can be booked; however, when canceling a waitlisted item it is simply removed from the waitlist list

from data import CHART, EVENTS, SHOWS

#Helper function for Level 3 to find the middle of a set of consecutive seats
def middle(spots):
    return (spots[0][1] + spots[len(spots) - 1][1]) / 2

#Helper function for Level 4 to change consecutive seats in the chart to X or O
def replace_seats(chart, start, size, replaceWith):
    return chart[start[0] - 1][:start[1] - 1] + (replaceWith * size) + chart[start[0] - 1][start[1] - 1 + size:]

def qualified_seats(chart, size):
    spots = all_spots(chart, size)
    newSpots = []

    for spot in spots:
        first = spot[0]
        last = spot[len(spot) - 1]

        if ((first[1] == 1 or chart[first[0] - 1][first[1] - 2] == "O")
                and (last[1] == len(chart[0]) or chart[last[0] - 1][last[1]] == "O")):
            newSpots.append(spot)

    return newSpots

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
    newSpots = qualified_seats(chart, size)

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
    newChart = chart.copy()
    assigned = {}
    sizes = {}
    waitlist = []

    print(events)

    for e in events:
        print(e)
        match e[0]:
            case "book":
                print("-book")
                seat = best_spot(newChart, e[2])
                if seat is None:
                    print("--waitlist")
                    sizes[e[1]] = e[2]
                    waitlist.append(e[1])
                else:
                    print("assigned")
                    assigned[e[1]] = seat
                    sizes[e[1]] = e[2]
                    newChart[seat[0] - 1] = replace_seats(newChart, seat, e[2], "X")
            case "cancel":
                print("-cancel")
                print(waitlist)
                if e[1] in assigned:
                    print("--assigned")
                    seat = assigned[e[1]]
                    newChart[seat[0] - 1] = replace_seats(newChart, seat, sizes[e[1]], "O")
                    del sizes[e[1]]
                    del assigned[e[1]]

                    newWaitlist = []

                    for w in waitlist:
                        seat = best_spot(newChart, sizes[w])
                        if seat is None:
                            newWaitlist.append(w)
                        else:
                            assigned[w] = seat
                            newChart[seat[0] - 1] = replace_seats(newChart, seat, sizes[w], "X")

                    waitlist = newWaitlist
                elif e[1] in waitlist:
                    print("--waitlist")
                    waitlist.remove(e[1])

    return newChart, assigned, newWaitlist


# -------- Level 5 --------
# One spot per show for a group that stays all night, with the fewest moves.
def marathon_plan(shows, size):
    return None


if __name__ == "__main__":
    # Try your functions here.
    chart = CHART.copy()
    print(chart)

    chart[2] = replace_seats(chart, (3, 4), 2, "X")
    print(chart)
