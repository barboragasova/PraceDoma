suspects = ["Alice", "Bob", "Charlie", "David", "Eve"]
print(suspects)

suspicious_weapons = ["knife"]
murder_weapon = "knife"

print(f"Murder weapon: {murder_weapon}")

Alice_job = "chef"
Bob_job = "teacher" 
Charlie_job = "engineer"
David_job = "doctor"
Eve_job = "lawyer"

print(f"Alice's job: {Alice_job}")
print(f"Bob's job: {Bob_job}")
print(f"Charlie's job: {Charlie_job}")
print(f"David's job: {David_job}")
print(f"Eve's job: {Eve_job}")

chef_item = "knife"
teacher_item = "book"
engineer_item = "hammer"
doctor_item = "stethoscope"
lawyer_item = "briefcase"

kitchen_items = ["knife", "fork", "spatula", "pan"]

if murder_weapon in kitchen_items:
    print(f"The murder weapon is {murder_weapon}.")
    print(f"Alice is the murderrer because she is a chef.")
else:
    print("The murder weapon is not in the kitchen.")
