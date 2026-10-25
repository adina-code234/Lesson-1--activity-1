"""
1) Ask for agent details.
   a) Ask the user to enter their real name.
   b) Ask the user to enter their favourite gadget.
   c) Store both inputs as text values.
"""
name = input("Enter your real name, agent:")
gadget = input("Enter your favorite gadget:")

"""
2) Store agent information.
   a) Create variables for agent number, speed rating, mission count, height, and active status.
   b) Use different data types such as integer, float, string, and Boolean.
"""
agent_number = 85
speed_rating = 12.5
mission_count = 20
height = 5.7
active_status = True
"""
3) Display each value and its data type.
   a) Print the agent name and gadget.
   b) Print number, rating, mission count, height, and active status.
   c) Use `type()` to show the data type of each value.
"""
print("agent name is", name , "type:" , type(name))
print("gadget is", gadget , "type:" , type(gadget))
print("mission count is", mission_count , "type:" , type(mission_count))
print("height is", height , "type:" , type(height))
print("active_status is", active_status , "type:" , type(active_status))
"""
4) Convert values into text.
   a) Use `str()` to convert numbers into strings.
   b) Convert the Boolean value into text.
   c) Print the converted values and their new data types.
"""
agent_string= str(agent_number)
active_string= str(active_status)
print("new agent number" , agent_string , type(agent_string))
print("new status" , active_string , type(active_string))

"""
5) Create a secret code name.
   a) Use slicing to get the first three letters of the name.
   b) Use negative indexing to get the last letter.
   c) Join both parts to create the code name.
"""
first_three = name[0:3]
last_letter = name[-1]
code_name = first_three + last_letter
"""
6) Reverse the gadget name.
   a) Use slicing with `[::-1]` to reverse the gadget text.
   b) Print the reversed gadget name.
"""
reverse_gadget = gadget[::-1]
print("reverse gadget name is", reverse_gadget)

"""

7) Build the badge message.
   a) Create separate lines for the agent badge.
   b) Use string concatenation to join text and variables.
   c) Use `.upper()` to make important badge text uppercase.
"""
badge_line1 = "Agent" + code_name.upper()
badge_line2 = "ID" + agent_string
badge_line3 = "Gadget code" + reverse_gadget
"""
8) Print the secret agent badge.
   a) Print a badge heading.
   b) Print all badge lines one by one.
   c) Print a closing line to complete the badge.
"""
print("SECRET AGENT CODE")
print(badge_line1)
print(badge_line2)
print(badge_line3)
