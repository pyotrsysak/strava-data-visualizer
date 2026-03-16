# TAC 116
# FINAL PROJECT OPTION 2
# Pyotr Sysak
# sysak@usc.edu

# OPTION 2: I got all my STRAVA exercise data and did some data display and scraping for my final project. Thank you!

from data_tools import load_activities, activity_types, filter_activities, last_activity, first_activity, type_count, fastest_activity, longest_activity, total_distance

def general_summary(df):
# This function takes in the data frame and gives a general summary on the activities
    print("""
    ------ General Summary ------
    """)
    print("Total activities:", len(df))
    # distance = total_distance(df)
    # print("Total distance:", distance)

    last = last_activity(df)

    if not last.empty: # making sure last activity is not empty and displaying its stats
        print("")
        print("Last activity:")
        print("  Date:", last["Activity Date Parsed"])
        print("  Type:", last["Activity Type"])
        print("  Name:", last["Activity Name"])
        if last["Activity Type"] == "Run":
            metric = "km"
        elif last["Activity Type"] == "Swim":
            metric = "yds"
        elif last["Activity Type"] == "Ride":
            metric = "mi"
        else:
            metric = "mi"
        print("Distance:", last["Distance"], metric) # using proper unites for display

    print("\nFirst activity for each type:")
    types = activity_types(df)
    for t in types: # going through each type to print the first activity from it
        first = first_activity(df, t)
        if not first.empty:
            print("Type:", t)
            print("  Date:", first["Activity Date Parsed"])
            print("  Name:", first["Activity Name"])

    print("\nRecordings per Activity:")
    counts = type_count(df) # how many recordings in each type
    for t, count in counts.items():
        print(t, ":", count)

def activity_choice(df):
# this function takes in a data frame and will ask the user to choose one type of activity
    types = activity_types(df)
    print("\nActivities:")
    i = 1
    for t in types: # printing proper amount of activities
        print(str(i) + ". " + t)
        i += 1
    print("\n")

    choice = input("Choose an activity: ")
    choice_clean = choice.strip()
    while int(choice_clean) not in range(1, len(types) + 1): # making sure choice is valid
        choice = input("Invalid choice. Choose an activity: ")

    return types[int(choice_clean) - 1]

def activity_menu(activity_type):
# this function accepts the activity type and displays the menu of options for it
    print("\nMenu for", activity_type + ":")
    print("""
    1 - Weekly Distance/Progression Visual
    2 - Furthest and Fastest Activity
    3 - Totals
    4 - Recommendation
    5 - Back to Main Menu
    """)

def activity_menu_result(df, activity_type):
# This function will act depending on the user's choice
    df_type = filter_activities(df, activity_type)
    # activity_menu(activity_type)
    choice_num = 0
    while choice_num != 5: # making sure choice is valid
        activity_menu(activity_type)
        choice = input("Enter your choice: ")
        choice_clean = choice.strip()
        while (not choice_clean.isdigit()) or int(choice_clean) not in range(1, 6):
            choice = input("Invalid choice. Enter again: ")
            choice_clean = choice.strip()

        choice_num = int(choice_clean)

        # properly branching depending on user's choice
        if choice_num == 1:
            progression_visual(df_type, activity_type)
        elif choice_num == 2:
            personal_bests(df_type, activity_type)
        elif choice_num == 3:
            activity_totals(df_type, activity_type)
        elif choice_num == 4:
            recommendation(df_type, activity_type)
        elif choice_num == 5:
            print("Returning to Main Menu")

import matplotlib.pyplot as plt # wanted to practice my graphing skills in python so importing matplotlib

def progression_visual(df_type, activity_type):
# this function will visualize the weekly distances for each type of activity
    print("\nWeekly distance for", activity_type + ":")

    if df_type.empty: # checking if its empty
        print("No activities yet")
        return

    weekly = df_type.groupby("Week")["Distance"].sum().sort_index() # grouping each distance by weeks

    # displaying using matplotlib
    plt.figure(figsize=(8, 4))
    plt.bar(weekly.index.astype(str), weekly.values)
    plt.title(f"Weekly Distance for {activity_type}")
    plt.xlabel("Week")
    plt.ylabel("Total Distance")
    plt.xticks(rotation=45)
    plt.grid(axis="y", linestyle="--", alpha=0.7)
    plt.tight_layout()
    plt.show()

def personal_bests(df_type, activity_type):
# this function displays the user's personal bests in each activity
    print("\nPersonal Records for", activity_type + ":")

    # making sure distances have the proper units
    if activity_type == "Run":
        metric = "km"
    elif activity_type == "Swim":
        metric = "yds"
    elif activity_type == "Ride":
        metric = "mi"
    else:
        metric = "mi"

    if df_type.empty:
        print("No activities yet")
        return

    longest = longest_activity(df_type)
    fastest = fastest_activity(df_type)

    # making sure not empty and printing values for longest and fastest activities
    if not longest.empty:
        print("Longest", activity_type, "distance:", longest["Distance"], metric)
        print("  Name:", longest["Activity Name"])
        print("  Date:", longest["Activity Date"])
    if not fastest.empty:
        print("Fastest", activity_type, "(quickest pace):")
        print("  Distance:", fastest["Distance"], metric)
        print("  Name:", fastest["Activity Name"])
        print("  Date:", fastest["Activity Date"])

def activity_totals(df_type, activity_type):
# this function will calculate and display the totals for each activity
    print("\nTotals for", activity_type + ":")

    # making sure distances have the proper units
    if activity_type == "Run":
        metric = "km"
    elif activity_type == "Swim":
        metric = "yds"
    elif activity_type == "Ride":
        metric = "mi"
    else:
        metric = "mi"

    # making sure the data frame is not empty
    if df_type.empty:
        print("No activities yet")
        return

    count = len(df_type)
    dist = total_distance(df_type)
    avg_dist = dist / float(count)
    avg_dist_rounded = round(avg_dist, 2) # rounding this distance to 2 decimal places

    print("Number of", activity_type, "activities:", count)
    print("  Total Distance:", dist, metric)
    print("  Average Distance:", avg_dist_rounded, metric)

def recommendation(df_type, activity_type):
# this function will give the user a recommendation based on the distance and speed of their last activity (These recommendations are totally subjective and are things I would do)
    print("\nRecommendation based on last", activity_type, "activity:")

    # making sure distances have correct units
    if activity_type == "Run":
        metric = "km"
    elif activity_type == "Swim":
        metric = "yds"
    elif activity_type == "Ride":
        metric = "mi"
    else:
        metric = "mi"

    # making sure its not empty
    if df_type.empty:
        print("No activities yet")
        return

    # displaying last activities
    last = df_type.iloc[-1]
    dist = last["Distance"]
    time = last["Elapsed Time"] / 60 # making sure this time is in minutes so its more intuitive to quantify
    pace = last["Pace"]

    activity = activity_type.strip().lower()

    # we will now branch depending on the activity
    # we will display the stats and then the recommendation
    # we will do this for each activity
    if activity == "swim":
        print("Last Swim:")
        print("  Distance:", round(dist, 2), metric)
        print("  Elapsed Time:", round(time, 2), "minutes")
        print("  Pace:", round(pace, 2), "min/"+metric)
        if dist < 500:
            if pace < 120:
                print("Recommendation: aim for a longer swim.")
            elif pace > 120:
                print("Recommendation: aim for a longer and quicker swim.")
        elif dist < 1200:
            if pace < 120:
                print("Recommendation: aim for a longer or a quicker swim.")
            elif pace > 120:
                print("Recommendation: aim for a longer and quicker swim.")
        elif dist < 2000:
            if pace < 120:
                print("Recommendation: keep this distance for another day, then switch to a shorter or slower swim.")
            elif pace > 120:
                print("Recommendation: aim for a little bit of a quicker swim.")
        else:
            print("Recommendation: rest day or different activity.")

    elif activity == "run":
        print("Last Run:")
        print("  Distance:", round(dist, 2), metric)
        print("  Elapsed Time:", round(time, 2), "minutes")
        print("  Pace:", round(pace, 2), "min/" + metric)
        if dist < 1.5:
            if pace < 420:
                print("Recommendation: aim for a longer run.")
            elif pace > 420:
                print("Recommendation: aim for a longer and quicker run.")
        elif dist < 5:
            if pace < 420:
                print("Recommendation: aim for a longer or a quicker run.")
            elif pace > 420:
                print("Recommendation: aim for a longer and quicker run.")
        elif dist < 10:
            if pace < 420:
                print("Recommendation: keep this distance for another day, they switch to a shorter or slower run.")
            elif pace > 420:
                print("Recommendation: aim for a little bit of a quicker run.")
        else:
            print("Recommendation: rest day or different activity.")

    elif activity == "ride":
        print("Last Ride:")
        print("  Distance:", round(dist, 2), metric)
        print("  Elapsed Time:", round(time, 2), "minutes")
        print("  Pace:", round(pace, 2), "min/" + metric)
        if dist < 15:
            print("Recommendation: aim for a longer ride.")
        elif dist < 30:
            print("Recommendation: keep this distance once more then consider a shorter ride.")
        elif dist < 50:
            print("Recommendation: aim for a shorter ride.")
        else:
            print("Recommendation: rest day or different activity.")

    else:
        print("Recommendation: get back to the tough stuff.")

def main_menu():
# displaying the main menu
    print("""
    MAIN MENU:
    1 - General Summary
    2 - Specific Activity Analysis
    3 - Quit
    """)

def main():
# holds our project
    csv_file = "activities.csv" # reading my STRAVA data
    df = load_activities(csv_file) # data frame

    print("\nTotal Activities Loaded:", len(df))

    # looping through choices
    choice_num = 0
    while choice_num != 3: # staying in the loop until you want to quit
        main_menu()
        choice = input("Enter your choice: ")
        choice_clean = choice.strip()
        while not (choice_clean.isdigit()) and int(choice_clean) in range(1,4): # making sure the choice is valid
            choice = input("Enter your choice: ")
            choice_clean = choice.strip()

        choice_num = int(choice_clean) # setting it to a num

        # branching accordingly
        if choice_num == 1:
            general_summary(df)
        elif choice_num == 2:
            activity_type = activity_choice(df)
            filtered = filter_activities(df, activity_type)
            if not filtered.empty: # making sure df not empty
                activity_menu_result(df, activity_type)
            else:
                print("Invalid Activity Type")
        elif choice_num == 3:
            print("Thank you and Goodbye!")
        else:
            print("Invalid Choice")

if __name__ == "__main__": # calling main
    main()