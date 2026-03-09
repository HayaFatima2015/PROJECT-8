mean1 = 28
mean2 = 41
mean3 = 10
wrong_number1 = 28
wrong_number2 = 41
wrong_number3 = 10
correct_number1 = 25
correct_number2 = 31
correct_number3 = 5
total_number = 4
sum = mean1+mean2+mean3*total_number
print("the sum of the 3 numbers are: ", sum)

num2 =sum-((wrong_number1)+(wrong_number2)+(wrong_number3)-(correct_number1)+(correct_number2)+(correct_number3))
print("sum - all the wrong_numbers - all the correct_numbers:",num2)

mean2 = num2/total_number
print("the new answer is now:",mean2)