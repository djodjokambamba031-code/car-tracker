basic_salary=int(input("enter employee baisc salary::"))
over_time_hour=int(input("enter the overtime hour worked::"))
overtimw_pay=0
net_pay=0
N_S_S_F=80
N_H_I_F=200
service_charge=100


if over_time_hour==50 or over_time_hour<50:
    overtimw_pay=300*over_time_hour
    gross_salary=basic_salary+overtimw_pay
    if gross_salary >=50000:
        pay_amount_payable=(14/100)*gross_salary
        net_pay=gross_salary-(pay_amount_payable+(N_S_S_F+N_H_I_F+service_charge))
        print(f"the gross pay is:{gross_salary} the PAYE is:{pay_amount_payable} and the Net pay is {net_pay}")
    elif gross_salary in range(40000,50000):
        pay_amount_payable=(12/100)*gross_salary
        net_pay=gross_salary-(pay_amount_payable+(N_S_S_F+N_H_I_F+service_charge))
        print(f"the gross pay is:{gross_salary} the PAYE is:{pay_amount_payable} and the Net pay is {net_pay}")
            
    
    elif gross_salary in range(35000,40000):
        pay_amount_payable=(11/100)*gross_salary
        net_pay=gross_salary-(pay_amount_payable+(N_S_S_F+N_H_I_F+service_charge))
        print(f"the gross pay is:{gross_salary} the PAYE is:{pay_amount_payable} and the Net pay is {net_pay}")
            
    elif gross_salary in range(25000,35000):
        pay_amount_payable=(8/100)*gross_salary
        net_pay=gross_salary-(pay_amount_payable+(N_S_S_F+N_H_I_F+service_charge))
        print(f"the gross pay is:{gross_salary} the PAYE is:{pay_amount_payable} and the Net pay is {net_pay}")
            
    elif gross_salary in range(16000,25000):
        pay_amount_payable=(5/100)*gross_salary
        net_pay=gross_salary-(pay_amount_payable+(N_S_S_F+N_H_I_F+service_charge))
        print(f"the gross pay is:{gross_salary} the PAYE is:{pay_amount_payable} and the Net pay is {net_pay}")
            
    elif gross_salary in range(9500,16000):
        pay_amount_payable=(3/100)*gross_salary
        net_pay=gross_salary-(pay_amount_payable+(N_S_S_F+N_H_I_F+service_charge))
        print(f"the gross pay is:{gross_salary} the PAYE is:{pay_amount_payable} and the Net pay is {net_pay}")
            


elif over_time_hour >50:
    overtimw_pay=350*over_time_hour
    gross_salary=basic_salary+overtimw_pay
    if gross_salary >=50000:
            pay_amount_payable=(14/100)*gross_salary
            net_pay=gross_salary-(pay_amount_payable+(N_S_S_F+N_H_I_F+service_charge))
            print(f"the gross pay is:{gross_salary} the PAYE is:{pay_amount_payable} and the Net pay is {net_pay}")
                
    elif gross_salary in range(40000,50000):
            pay_amount_payable=(12/100)*gross_salary
            net_pay=gross_salary-(pay_amount_payable+(N_S_S_F+N_H_I_F+service_charge))
            print(f"the gross pay is:{gross_salary} the PAYE is:{pay_amount_payable} and the Net pay is {net_pay}")
                
    elif gross_salary in range(35000,40000):
            pay_amount_payable=(11/100)*gross_salary
            net_pay=gross_salary-(pay_amount_payable+(N_S_S_F+N_H_I_F+service_charge))
            print(f"the gross pay is:{gross_salary} the PAYE is:{pay_amount_payable} and the Net pay is {net_pay}")
                
    elif gross_salary in range(25000,35000):
            pay_amount_payable=(8/100)*gross_salary
            net_pay=gross_salary-(pay_amount_payable+(N_S_S_F+N_H_I_F+service_charge))
            print(f"the gross pay is:{gross_salary} the PAYE is:{pay_amount_payable} and the Net pay is {net_pay}")
                
    elif gross_salary in range(16000,25000):
            pay_amount_payable=(5/100)*gross_salary
            net_pay=gross_salary-(pay_amount_payable+(N_S_S_F+N_H_I_F+service_charge))
            print(f"the gross pay is:{gross_salary} the PAYE is:{pay_amount_payable} and the Net pay is {net_pay}")
                
    elif gross_salary in range(9500,16000):
            pay_amount_payable=(3/100)*gross_salary
            net_pay=gross_salary-(pay_amount_payable+(N_S_S_F+N_H_I_F+service_charge))
            print(f"the gross pay is:{gross_salary} the PAYE is:{pay_amount_payable} and the Net pay is {net_pay}")
                
    
    


