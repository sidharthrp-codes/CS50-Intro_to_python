total_bill=int(input("What is the total cost?"))
tip_percent=int(input("How much are we tipping in percent?"))
people=int(input("How many people were at the dinner"))
new_percent=tip_percent/100
total_amount=total_bill*new_percent+total_bill
cost_per_person=total_amount/people
print(f"Each person owes {cost_per_person} for the bill")