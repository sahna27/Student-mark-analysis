names = ["Hamna", "Aisha", "Rahul", "John", "Sara"]
marks = [85, 92, 35, 76, 45]

#total marks
total=0
for i in marks:
    total=+total+i
print("Total marks:",total)

#average mark
average=total/len(marks)
print("Average:",average)

#Highest and Lowest Marks
print("Highest marks:",max(marks))
print("lowest marks:",min(marks))

#Count Pass and Fail Students
passed=0
failed=0

for i in marks:
    if i>=35:
        passed+=1
    else:
        failed+=1

print("Passed Students:",passed)
print("Failed Students:",failed)

#Topper Name
highest=max(marks)
for i in range(4):
    if marks[i]==highest:
        print("Topper Name:",names[i])

#Students Scoring Above 80
for i in range(4):
    if marks[i]>80:
        print("scoring above 80:",names[i],marks[i])

        
