import pytest

"""Starter tests for the weather module.

These tests deliberately cover only ordinary examples. They show how pytest works,
but they are not a sufficient test suite for the specification in SPECIFICATION.md.
"""

from weather import (
    average_temperature,
    filter_by_temperature,
    hottest_measurement,
    parse_measurement,
    parse_time,
)


def test_parse_time_regular_time():
    assert parse_time("14:21") == 861

@pytest.mark.parametrize("zahl, erwartet", [("14:21", 861),("00:00", 0),("23:59",1439)])
def test_parse_time(zahl, erwartet):
    assert parse_time(zahl) == erwartet 

def test_parse_time_too_much_hour():
    with pytest.raises(ValueError):
        parse_time("25:00")

def test_parse_time_too_much_minute():
    with pytest.raises(ValueError):
        parse_time("00:60")



def test_parse_measurement_regular_line():
    assert parse_measurement("Köln;14:21;21.7") == ("Köln", 861, 21.7)



def test_parse_measure_1_int():
    with pytest.raises(ValueError):
        parse_measurement("Köln;861;217")


def test_parse_measure_1_float():
    with pytest.raises(ValueError):
        parse_measurement("Köln, 861.00, 21.7")


def test_parse_measure_1_leer():
    with pytest.raises(ValueError):
        parse_measurement(",861,21.7")


def test_parse_measure_1_temp():
    with pytest.raises(ValueError):
        parse_measurement("Köln, 861, 217")






# def test_filter_by_temperature_regular_values(measurements):
#     measurements = [
#         ("Köln", 600, 10.0),
#         ("Düsseldorf", 720, 18.5),
#         ("Bonn", 900, 25.0),
#     ]


    
    


def test_average_temperature_regular_values():
    measurements = [
        ("Köln", 600, 10.0),
        ("Köln", 720, 20.0),
    ]

    assert average_temperature(measurements, "Köln") == 15.0

def test_average_temperature_exakt_city():
    with pytest.raises(ValueError):
        parse_measurement("koeln, 600, 10.0")

def test_average_temperature_case_sensetive():
    with pytest.raises(ValueError):
        parse_measurement("köln, 600, 10.0")


def test_average_temperature_case_sensetive():
    with pytest.raises(ValueError):
        parse_measurement(" ")




def test_hottest_measurement_with_unique_maximum():
    measurements = [
        ("Köln", 600, 10.0),
        ("Düsseldorf", 720, 25.0),
       ("Bonn", 900, 20.0),
    ]

    assert hottest_measurement(measurements) == ("Düsseldorf", 720, 25.0)
