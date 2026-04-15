# take marks as input from user
print("Enter Marks Obtained in 4 Subjects: ")
math = int(input("maths :"))
english = int(input("english :"))
french = int(input("french :"))
science = int(input("science :"))

# Let's calculate the percentage of marks
sum = math+english+science+french
print("sum of math,english,science and french = ",sum)

perc = (sum/400)*100

print(end="Percentage Mark = ")
print(perc)