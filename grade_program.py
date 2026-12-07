#!/usr/bin/env python3
# Created by: Alex OBrien
# Created on: December 7, 2026
# This program is a grade percentage calculator
# that will tell the user their grade with
# the mark they're given (ie. 4+, 3-, 2)

level = input("Enter the level (e.g., 4+, 3-, 2): ").strip()

# comparing user input to grade %
if level == "4+":
    mark = 97
elif level == "4":
    mark = 90
elif level == "4-":
    mark = 83
elif level == "3+":
    mark = 78
elif level == "3":
    mark = 75
elif level == "3-":
    mark = 71
elif level == "2+":
    mark = 68
elif level == "2":
    mark = 65
elif level == "2-":
    mark = 61
elif level == "1+":
    mark = 58
elif level == "1":
    mark = 55
elif level == "1-":
    mark = 51
else:
    # catching invalid input / input that isn't a grade
    print("Not a valid mark, please restart and try again.")
    mark = None

#prints mark back to user
if mark is not None:
    print(f"The mark is: {mark}%")
