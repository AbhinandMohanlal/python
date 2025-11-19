apple=15.5
orange=20
grape=10.25

total_volume=apple+orange+grape
print("Total volume of fruits:", total_volume)

total_int = int(total_volume)
print("Total volume (integer):", total_int)

total_str = str(total_volume)
print("The shop sold a total of "+total_str+" units of fruit today.")

import random
additional_bonus= random.randint(5,10)
final_total= total_volume + additional_bonus
print("Final total volume after bonus:", final_total)