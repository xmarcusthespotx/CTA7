#create dictionary for course number and room number
number_room_dict={"CSC101": 3004, "CSC102": 4501, "CSC103": 6755, "NET110": 1244, "COM241": 1411}
#create dictionary for course number and instructor
number_instructor_dict={"CSC101": "Haynes", "CSC102": "Alvarado", "CSC103": "Rich", "NET110": "Burke", "COM241": "Lee"}
#create dictionary for course number and meeting room
number_mtg_time_dict={"CSC101": "8:00 a.m.", "CSC102": "9:00 a.m.", "CSC103": "10:00 a.m.", "NET110": "11:00 a.m.", "COM241": "1:00 p.m."}
#print(number_room_dict)
#print(number_instructor_dict)
#print(number_mtg_time)

#ask user to input course number, if course number exists reference course data from dictionaries
while True:
    course_number = input("Please enter the desired course number in the format XXXXXX, available courses are CSC101, CSC102, CSC103, NET110, and COM241: ").upper()
    if course_number in number_room_dict:
        room_number = number_room_dict[course_number]
        instructor = number_instructor_dict[course_number]
        mtg_time = number_mtg_time_dict[course_number]
        print(f"Course Number: {course_number}\nRoom Number: {room_number}\nInstructor: {instructor}\nMeeting Time: {mtg_time}")

        #Ask user if they would like to look up another course
        new_courselookup = input("Would you like to look up another course (Y/N): ").strip().upper()
        if new_courselookup != 'Y':
            print("Good Luck!")
            break
    else:
        #if user enters a course that does not exist
        print("Invalid course number, please enter valid course number in the format XXXXXX")