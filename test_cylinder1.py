"""
Test file for cylinder.py using plain Python asserts.
Author: CHETAN
Student ID: 100969214
Date: 2025-10-30
"""

from cylinder import volume_cylinder, area_cylinder

def float_equal(a, b, tol=1e-4):
    """Helper function to compare floats with tolerance."""
    return abs(a - b) < tol

def test_volume():
    # Volume = π * r^2 * h
    assert float_equal(volume_cylinder(1, 2), 1.5708), "Volume test 1 failed"
    assert float_equal(volume_cylinder(0.1, 4), 0.031416), "Volume test 2 failed"
    assert float_equal(volume_cylinder(2, 1), 3.1416), "Volume test 3 failed"

def test_area():
    # Surface area = 2 * π * r * (r + h)
    assert float_equal(area_cylinder(1, 2), 7.8540), "Area test 1 failed"
    assert float_equal(area_cylinder(0.1, 4), 1.2723), "Area test 2 failed"
    assert float_equal(area_cylinder(2, 1), 12.5664), "Area test 3 failed"

def test_negative_height():
    try:
        volume_cylinder(1, -1)
        assert False, "Volume with negative height did not raise ValueError"
    except ValueError:
        pass

    try:
        area_cylinder(1, -1)
        assert False, "Area with negative height did not raise ValueError"
    except ValueError:
        pass

if __name__ == "__main__":
    test_volume()
    test_area()
    test_negative_height()
    print("All tests passed!")
