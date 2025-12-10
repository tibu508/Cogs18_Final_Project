from habit_module import daily_completion, weekly_summary, add_record

def test_daily_completion_basic():
    # A sample day: 2 habits completed, 1 missed
    day = {"exercise": True, "read": False, "sleep early": True}
    result = daily_completion(day)
    assert result == 2/3

def test_add_record_appends():
    history = []
    # Create a day of data: 
    today_record = {"exercise": True, "read": True}
    new_history = add_record(history, today_record)
    # Check that history now has 1 item and that item is today_record
    assert len(new_history) == 1
    assert new_history[0] == today_record


def test_weekly_summary_basic():
    # Create two days of data: 
    # Day 1: exercise missed once, read missed once
    # Day 2: both exercise and read missed
    history = [{"exercise": True, "read": False}, 
               {"exercise": False, "read": False}]
    summary = weekly_summary(history)
    # Average completion:
    #   day1 = 1/2 = 0.5
    #   day2 = 0/2 = 0.0
    #   avg  = (0.5 + 0.0) / 2 = 0.25
    assert abs(summary["average_completion"] - 0.25) < 1e-6
    # Compute expected most-missed habit manually
    miss_count = {}
    for day in history:
        for habit, done in day.items():
            if not done:
                miss_count[habit] = miss_count.get(habit, 0) + 1
    expected_most_missed = max(miss_count, key=miss_count.get)

    # Check if function result matches manual calculation
    assert summary["most_missed_habit"] == expected_most_missed