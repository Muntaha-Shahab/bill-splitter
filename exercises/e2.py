total_bill = 100.00
people = 3

share = total_bill / people
rounded_share = round(share, 2)

total_collected = rounded_share * people
missing_paisa = round(total_bill - total_collected, 2)

print("Total Bill: Rs", total_bill)
print("Number of People:", people)
print("Share Per Person: Rs", rounded_share)
print("Total Collected: Rs", total_collected)
print("Missing Paisa: Rs", missing_paisa)