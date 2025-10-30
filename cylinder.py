"""
Cylinder calculator: volume and surface area with exceptions.
TPRG 2131 Fall 202x Test 1
Author: CHETAN
Student ID: 100969214
Date: 2025-10-30
"""

import math

def volume_cylinder(diameter, height):
    """Return the volume of a cylinder given diameter and height."""
    if height < 0:
        raise ValueError("Height cannot be negative.")
    radius = diameter / 2
    return math.pi * radius ** 2 * height

def area_cylinder(diameter, height):
    """Return the total surface area of a cylinder given diameter and height."""
    if height < 0:
        raise ValueError("Height cannot be negative.")
    radius = diameter / 2
    return 2 * math.pi * radius * (radius + height)

def main():
    """Main loop to calculate cylinder volume and area."""
    print("Cylinder Calculator (press CTRL-C to quit)\n")
    try:
        while True:
            try:
                diameter = float(input("Enter cylinder diameter: "))
                height = float(input("Enter cylinder height: "))

                vol = volume_cylinder(diameter, height)
                area = area_cylinder(diameter, height)

                print(f"Volume = {vol:.4f}")
                print(f"Area   = {area:.4f}\n")

            except ValueError as e:
                print(f"Please enter a positive value for height. ({e})\n")

    except KeyboardInterrupt:
        print("\nGoodbye!")

if __name__ == "__main__":
    main()
