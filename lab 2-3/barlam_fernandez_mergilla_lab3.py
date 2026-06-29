# Laboratory Exercise No.2 & 3
# FILE HANDLING

import csv
import re

def parse_data(input_file: str, names: list) -> str:
    try:
        with open(f"{input_file}.csv", mode="r", encoding="utf-8", errors="replace") as csvfile, \
             open(output_file, mode="w", encoding="utf-8") as txtfile, \
             open("cool_man.txt", mode="r", encoding="utf-8") as coolfile:

            csv_reader = csv.reader(csvfile)
            headers = next(csv_reader)

            user_input = names[0].strip().title()  # Normalize user input

            for row in csv_reader:
                last_name = row[1].strip().title()
                first_name = row[2].strip().title()
                student_number = row[0].strip()

                # Check if the input matches Last Name, Student Number, or Full Name
                if user_input == last_name or user_input == student_number or user_input == f"{first_name} {last_name}":
                    student_info = (f"Full Name: {first_name} {row[3][0].strip().title()}. {last_name}\n" \
                                    f"{headers[0]}: {student_number}\n" \
                                    f"{headers[6]}: {row[6]}\n" \
                                    "\n")

                    txtfile.write(student_info)

            txtfile.write(coolfile.read())

            return student_info
    except FileNotFoundError as e:
        print(f"Error: {e}. Double check the accuracy of the file path.")
    except csv.Error as e:
        print(f"CSV error: {e}. Please make sure the format of the CVS file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    try:
        names = []
        input_file = "BSCPE1-3"
        output_file = "output_barlam_fernandez_mergilla.txt.txt"

        user_input = input("Enter a full name (excluding middle initial) or student number: ").strip()
        names.append(user_input)

        parsed_data = parse_data(input_file, names)

        if parsed_data:
            print(parsed_data)
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
