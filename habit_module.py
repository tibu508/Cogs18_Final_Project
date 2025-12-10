def record_day(habit_list):
    """
    Ask the user to input whether each habit was completed today.
    This function interactively prompts the user for each habit in the provided list,
    asking if the habit was completed today. 
    The input is expected to be 'y', 'yes', 'n', or 'no'.
    The responses are converted to boolean values (True if completed, False if not).

    Parameters
    ----------
    habit_list : list of str
        A list of habit names to record for today.

    Returns
    -------
    dict
        A dictionary where each key is a habit name from habit_list and
        the corresponding value is True if the user completed the habit today,
        or False otherwise.
    """
    today_record = {} # Initialize an empty dictionary to store today's habit completion
    
    for habit in habit_list:
        # Keep asking until user enters a valid response
        while True:
            # Ask user if the habit was done today and normalize input
            answer = input(f"Did you complete '{habit}' today? (y/n): ").strip().lower()
            if answer in ["y", "yes", "n", "no"]:
                break
            print("Please enter 'y' or 'n'.") # Prompt user for valid input
        today_record[habit] = answer in ["y", "yes"]
    return today_record
    
def add_record(history, today_record):
    """
    Add today's record (dict) into the history (list).
    This function appends a dictionary representing today's habit completion 
    to the list of previous days (history). 
    Each dictionary in history should have habit names as keys and boolean values 
    indicating whether the habit was completed.

    Parameters
    ----------
    history : list of dict
        A list where each element is a dictionary representing one day's habit record.
    today_record : dict
        A dictionary representing today's habit completion, with habit names as keys
        and boolean values (True if completed, False if not).

    Returns
    -------
    history : list of dict
        The updated history list including today's record.
    """
    # Add today's record at the end of the list "history"
    history.append(today_record) 
    return history

def daily_completion(today_record):
    """
    Calculate today's completion rate between 0 and 1.

    Parameters
    ----------
    today_record : dict
        A dictionary representing today's habit completion, with habit names as keys

    Returns
    -------
    float
        The fraction of habits completed today, between 0.0 and 1.0.
        Returns 0.0 if today_record is empty.
    """
    done = 0 # Initialize counter for completed habits

    # If there are no habits recorded today, return 0.0
    if len(today_record) == 0:
        return 0.0

    total = len(today_record) # Total number of habits
    # Count how many habits were completed (value == True)
    for v in today_record.values():
        if v == True:
            done += 1

    return done / total

def weekly_summary(history):
    """
    Give a summary of the week's data.
    This function calculates the average daily completion rate over the week
    and identifies the most frequently missed habit. 
    If there are no missed habits, 'most_missed_habit' will be None. 
    If the history is empty, the average completion will be 0.0.

    Parameters
    ----------
    history : list of dict
        A list where each element is a dictionary representing one day's habit record.

    Returns
    -------
    dict
        A dictionary with two keys:
        - "average_completion" (float): the average fraction of habits completed per day.
        - "most_missed_habit" (str or None): the habit that was missed most frequently,
          or None if no habits were missed.
    """
    # Return default if history is empty
    if len(history) == 0:
        return {"average_completion": 0.0, "most_missed_habit": None}

    # Calculate daily completion rates for each day
    daily_rates = []
    for day in history:
        rate = daily_completion(day)
        daily_rates.append(rate)
    
    # Calculate average completion rate over the week
    average_completion = sum(daily_rates) / len(daily_rates)

    # Count how many times each habit was missed
    miss_count = {}
    for day in history:
        for habit, done in day.items():
            if done == False:
                if habit not in miss_count:
                    miss_count[habit] = 1
                else:
                    miss_count[habit] += 1

    # Determine the most frequently missed habit
    if len(miss_count) == 0:
        most_missed = None
    else:
        most_missed = None
        max_number_missed = -1
        for habit, count in miss_count.items():
            # Find out the most missed by comparing algorithm
            if count > max_number_missed:
                max_number_missed = count
                most_missed = habit

    return {"average_completion": average_completion, "most_missed_habit": most_missed}
