"""
Task 3: Hotel Room Allocation
Hill View Hotel tracked room occupancy as follows:

rooms = {"101": "Alice", "102": "Bob", "103": "Charlie"}

During the evening:
- A new guest "Daisy" was checked into room 104.
- Room 102 was vacated after Bob checked out.
- A last-minute cancellation happened for the most recently allocated room just after the manager backed up the current allocation.
"""

rooms = {"101": "Alice", "102": "Bob", "103": "Charlie"}
rooms.update({"Daisy" : 104})
rooms.pop("102")
backup = rooms.copy()
rooms.popitem()
print(rooms)

