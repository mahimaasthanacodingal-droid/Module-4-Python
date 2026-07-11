Wrong_mean=38
wrong_number=36
correct_number=56
total_numbers=40

#sum of 40 numbers
Wsum = Wrong_mean*total_numbers
print("The Wrong sum of 40 numbers:",Wsum)

#correct sum of these numbers
Correct_sum=(Wsum-wrong_number)+correct_number
print("CORRECTED SUM",Correct_sum)

#the correct mean
mean=Correct_sum/total_numbers
print("Correct Mean is ", mean)
