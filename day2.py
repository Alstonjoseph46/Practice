print("welcome to the tip calculator")
bill=float(input("ENTER THE TOTAL AMOUNT OF BILL"))
tip=float(input("how much tip you would like to give 10_15_20"))
people=int(input("with how may people you would like to split the bill"))
#so to get percentage bill with tip
bill_with_tip=(tip/100*bill+bill)
print("this is bill with tip" +str(bill_with_tip))
bill_per_person=(round(bill_with_tip/people,2))
final_bill=bill_per_person
# print(str("each person should pay$ "+ str(final_bill)))
# print(f"each person should pay: ${final_bill}")
print(f"each person should pay: ${final_bill}")