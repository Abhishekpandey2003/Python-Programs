### `Problem 1`: Write a program that will give you in hand monthly salary after deduction on CTC - HRA(10%), DA(5%), PF(3%) and taxes deduction as below:

#> Salary(Lakhs) : Tax(%)

#*   Below 5 : 0%
#*   5-10 : 10%
#*   10-20 : 20%
#*   aboove 20 : 30%
ctc = float(input('Enter your Annual CTC (in Lakhs): '))

# Deductions
hra = ctc * 0.10  # HRA: 10%
da = ctc * 0.05   # DA: 5%
pf = ctc * 0.03   # PF: 3%
deductions = hra + da + pf

# Tax calculation based on salary slabs
if ctc < 5:
    tax_rate = 0
elif 5 <= ctc < 10:
    tax_rate = 0.10
elif 10 <= ctc < 20:
    tax_rate = 0.20
else:
    tax_rate = 0.30

tax = ctc * tax_rate
annual_in_hand = ctc - (deductions + tax)
monthly_in_hand = annual_in_hand / 12

print(f'Annual CTC: ₹{ctc} Lakhs')
print(f'HRA Deduction (10%): ₹{hra} Lakhs')
print(f'DA Deduction (5%): ₹{da} Lakhs')
print(f'PF Deduction (3%): ₹{pf} Lakhs')
print(f'Tax Deduction ({int(tax_rate * 100)}%): ₹{tax} Lakhs')
print(f'Annual In-Hand Salary: ₹{annual_in_hand:.2f} Lakhs')
print(f'Monthly In-Hand Salary: ₹{monthly_in_hand:.2f} Lakhs')



