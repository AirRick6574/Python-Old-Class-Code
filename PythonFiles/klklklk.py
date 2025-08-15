#Pretty Important code at understanding how classes and counters work 
#Run in python Tutor


# "New" means new compared to previous level
class Shape:
    default_color = 'red'
    # New: Change from background_color
    count = 0

    def __init__(self):
        Shape.count += 1
        self.number = self.count
        self.color = self.default_color

    def print_description(self):
        print(f'{self.number} of {self.count} - {self.color}')

shape1 = Shape()
shape2 = Shape()
shape2.color = 'teal'

print(Shape.count)
shape1.print_description()
shape2.print_description()



"""
In method setup() of the ClubMember class, perform the following tasks:

Increment class attribute members_count.
Assign instance attribute member_id with the value of members_count.
Assign instance attribute member_name with parameter applicant_name.
Click here for example
Ex: If the input is Tim Tia Kay, then the output is:
Tim's member ID is 1.
Tia's member ID is 2.
Kay's member ID is 3.
The club has 3 members.

Note: ClubMember.members_count should be used when modifying class attribute members_count.
"""




class ClubMember:
    members_count = 0
    
    def __init__(self):
        self.member_name = 'empty'
        self.member_id = 0

    def setup(self, applicant_name):
        ClubMember.members_count += 1
        self.member_id = self.members_count
        self.member_name = applicant_name
        
    
    def print_value(self):
        print(f"{self.member_name}'s member ID is {self.member_id}.")

for applicant_name in input().split():
    new_member = ClubMember()
    new_member.setup(applicant_name)
    new_member.print_value()
print(f'The club has {ClubMember.members_count} members.') 