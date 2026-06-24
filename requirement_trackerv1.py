#Business requirement and change requests tracker 
#Creating Requirements capture form

print("Requirements intake form")
req_id=input("Enter Requirement Form:")
title=input("Enter Requirement title:")
priority=input("Enter Priority:")
stakeholder=input("Enter Stakeholder name:")
requirement=[req_id,title,priority,stakeholder]
print("\nRequirement Captured Successfully")
print("Requirement ID:", requirement[0])
print("Title:", requirement[1])
print("Priority:", requirement[2])
print("Stakeholder:", requirement[3])

#Adding logic using conditions
priority=input("Enter Priority:")
if priority == "High":
    print("Escalate for review")
elif priority == "Medium":
    print("Review in current sprint")
else:
    print("Add to Backlog")

#Future Enhancement 
req_type = input("Functional or Non-Functional: ")

if req_type == "Functional":
    print("Send to Development Team")
else:
    print("NA")