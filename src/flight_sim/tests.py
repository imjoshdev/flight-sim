import pytest
from flight_sim import gravity;

def test_gravity():
    range = gravity(20, 30, 9.81);
    assert range.flight_time is 35.311943069701876;
    assert range.maximum_height is 5.096839959225279;
    assert range.flight_time is 2.0387359836901116;
