import calendar

year = 2023
month = 11

# Display the calendar for the given year and month
cal = calendar.TextCalendar(calendar.SUNDAY)  # Create a calendar object
month_calendar = cal.formatmonth(year, month)  # Get the calendar for the specified year and month

print(month_calendar)
