from habit_module import daily_completion, weekly_summary, add_record

def test_daily_completion_basic():
    day = {"exercise": True, "read": False, "sleep early": True}
    result = daily_completion(day)
    assert result == 2/3

def test_add_record_appends():
    history = []
    today_record = {"exercise": True, "read": True}
    new_history = add_record(history, today_record)
    assert len(new_history) == 1
    assert new_history[0] == today_record


def test_weekly_summary_basic():
    history = [{"exercise": True, "read": False}, {"exercise": False, "read": False},]
    summary = weekly_summary(history)
    assert abs(summary["average_completion"] - 0.25) < 1e-6
    assert summary["most_missed_habit"] == "read"