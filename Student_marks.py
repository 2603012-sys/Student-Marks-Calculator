m=int(input(" enter maths mark"))
p=int(input(" enter python mark"))
c=int(input("enter chemistry mark"))
total_marks=m+p+c
average_mark=total_marks/3
if average_mark>=80:
  print("grade A")
elif average_mark>=60:
  print("grade B") 
else:
   print("grade C")
