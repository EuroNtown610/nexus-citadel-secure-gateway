messy_record = "   aNTHONY.fRaZiEr@SECURE-DATA.NET   "
delimiter = "@"
clean_record = messy_record.strip().lower()
at_position = clean_record.find(delimiter)
username = clean_record[:at_position]
name_badge = username.replace(".", " ").title()
print("Cleaned name badge:", name_badge)