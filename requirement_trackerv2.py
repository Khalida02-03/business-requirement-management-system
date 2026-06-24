print("Requirements intake form")
req_id=input("Enter Requirement ID(Ex: REQ001):")
title=input("Enter Requirement title:")
priority=input("Enter Priority(High/Medium/Low):")
req_type=input("Enter Requirement type(functional/non-functional):")

#using slicing 
if req_id[:3]=="REQ":
    print("valid Reduirement id")
else:
    print("Invalid Requirement")

#Tuples
stakeholders=("Business User", "Product Owner", "Developer", "Technical lead")
#sets
tags={
    "Business User",
    "Product Owner",
    "Technical Lead"
}
#Nested Dictionary
requirement={
    "Requirement_ID": req_id,
    "Details": {
        "Title": title,
        "Priority": priority,
        "Type": req_type,
        "Status": "Open"
    },
    "Stakeholders": stakeholders,
    "Tags": tags

}
print("Requirement created")
print(requirement)

# Business Rule 1

if priority == "High":
    print("\nAction: Escalate for Immediate Review")

elif priority == "Medium":
    print("\nAction: Review in Current Sprint")

else:
    print("\nAction: Move to Backlog")

# Business Rule 2

if req_type == "Functional":
    print("Assign to Development Team")

else:
    print("Assign to Architecture Team")

# Dictionary Access

print("Requirement Summary")

print("Requirement ID :", requirement["Requirement_ID"])

print("Title :", requirement["Details"]["Title"])

print("Priority :", requirement["Details"]["Priority"])

print("Status :", requirement["Details"]["Status"])

# Dictionary Methods

print("\nDictionary Keys")

print(requirement.keys())

print("\nDictionary Values")

print(requirement.values())

# Set Methods

requirement["Tags"].add("Technical")

print("\nUpdated Tags")

print(requirement["Tags"])

# String Slicing

print("\nRequirement Prefix")

print(req_id[:3])

# Palindrome Check

code = input("\nEnter Validation Code: ")

if code == code[::-1]:
    print("Palindrome Code")

else:
    print("Not a Palindrome Code")