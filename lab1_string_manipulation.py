"""
Laboratory Exercise #1
STRING MANIPULATION
"""

# do not change the function signature
def format_date(input_date: str) -> str:
    # Remove extra whitespaces
    input_date = " ".join(input_date.strip().split())
    day = None
    month = None
    year = None

   
    # List of month names
    months = ["January", "February", "March", "April", "May", "June",
              "July", "August", "September", "October", "November", "December"]
    
    max_days = {"January": 31, "February": 29, "March": 31, "April": 30, "May": 31, "June": 30,
        "July": 31, "August": 31, "September": 30, "October": 31, "November": 30, "December": 31}
    
    # Checking for EUR (DD.MM.YYYY)
    if "." in input_date:
        date = input_date.split(".")
        if len(date) == 3:
            day, month, year = date
    
    # Checking for USA (MM/DD/YYYY)
    elif "/" in input_date:
        date = input_date.split("/")
        if len(date) == 3:
            month, day, year = date
    
    # Checking for ISO (YYYY-MM-DD)
    elif "-" in input_date:
        date = input_date.split("-")
        if len(date) == 3:
            year, month, day = date

    # Checking for JIS (YYYYMMDD)
    elif input_date.isdigit() and len(input_date) == 8:
        year = input_date[:4]
        month = input_date[4:6]
        day = input_date[6:]
    
    # Checking for DMY (Day Month, Year) or YMD (Year Month Day)
    else:
        date = input_date.split()
        if len(date) == 3:
            if date[0].isdigit() and len(date[0]) == 4:
                # YMD Format (Year Month Day)
                year, month, day = date
            else:
                # DMY Format (Day Month, Year)
                day, month, year = date

    if not (day and month and year):
        return "Invalid date format"
           
    # Convert month to full name if numeric
    if month.isdigit():
        if 1 <= int(month) <= 12:
            month = months[int(month) - 1]
        else:
            return "Invalid month"
    else:
        # Ensure the month is capitalized correctly
        month = month.capitalize()
        #Remove commas before the month
        if "," in month:
            month = month.rstrip(",")
        if month not in months:
            return "Invalid month"
    
    # Validate the day
    if not day.isdigit() or not (1 <= int(day) <= max_days[month]):
        return "Invalid day"

    return f"{month} {int(day):02d}, {year}"

if __name__ == "__main__":
    # Get user input
    user_input = input("Enter date: ")
    # Format the date
    date = format_date(user_input)
    # Print the formatted date
    print("Date:", date)
