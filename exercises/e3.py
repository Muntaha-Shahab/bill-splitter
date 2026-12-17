bill = 1000.00

sales_tax_rate = 0.16
tip_rate = 0.10

sales_tax = bill * sales_tax_rate
bill_after_tax = bill + sales_tax

tip = bill_after_tax * tip_rate
final_bill = bill_after_tax + tip

print("Original Bill: Rs", bill)
print("Sales Tax: Rs", sales_tax)
print("Bill After Tax: Rs", bill_after_tax)
print("Tip: Rs", tip)
print("Final Bill: Rs", round(final_bill, 2))