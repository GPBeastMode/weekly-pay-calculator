hourly_rate = float(input("what is your hourly pay rate? "))
hours = float(input("how many hours did you work this week? "))
if hours > 40:
    regular_pay = 40* hourly_rate
    overtime_hours = hours - 40
    overtime_pay = overtime_hours * (hourly_rate * 1.5)
    total_pay = regular_pay + overtime_pay
else:
    total_pay = hourly_rate * hours 
take_home_pay = total_pay * 0.85
print(f"your total gross pay is ${total_pay:.2f}.")
print(f"your estimated take-home pay is ${take_home_pay:.2f}.")