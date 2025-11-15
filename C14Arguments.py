def total_calc(bill_amount,tip_perc):
    tip=(tip_perc/100)*bill_amount
    total= bill_amount+tip
    total=round(total,2)
    print(f"please pay ${total}")
total_calc(120,10)