nssf = 80
nhif = 200
service_charge = 100

basic_salary = float(input("Enter basic salary: "))
overtime_hours = float(input("Enter overtime hours worked: "))

if overtime_hours <= 50:
    overtime_pay = overtime_hours * 300
else:
    extra_hours = overtime_hours - 50
    overtime_pay = (50 * 300) + (extra_hours * 350)

gross_pay = basic_salary + overtime_pay


if gross_pay >= 50000:
    rate = 14
elif gross_pay >= 40000:
    rate = 12
elif gross_pay >= 35000:
    rate = 11
elif gross_pay >= 25000:
    rate = 8
elif gross_pay >= 16000:
    rate = 5
elif gross_pay >= 9500:
    rate = 3
else:
    rate = 0


paye = gross_pay * rate / 100


net_pay = gross_pay - (paye + (nssf + nhif + service_charge))


print("Gross Pay: Ksh", gross_pay)
print("PAYE Amount: Ksh", paye)
print("Net Pay: Ksh", net_pay)