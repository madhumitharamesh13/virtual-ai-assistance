from src.datetime_utils import (
    get_current_date,
    get_current_time,
    get_current_datetime
)

def test_get_datetime():
    date = get_current_date()
    time = get_current_time()
    datetime_value = get_current_datetime()

    assert isinstance(date,str)
    assert isinstance(time,str)
    assert isinstance(datetime_value,str)

    assert len(date) > 0
    assert len(time) > 0
    assert len(datetime_value) > 0

    print("All date and time tests passed!")

test_get_datetime()