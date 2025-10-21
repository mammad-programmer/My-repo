nums = (input("how many students are there ? :"))
nums = int(nums.strip())
students = {}
scorelist = []
counts = 0
for i in range(1,nums+1):
  name = input(f"enter name of student#{i}")
  score = int(input(f"enter {name}'s score : "))
  students.setdefault(name,score)
for names , scores in students.items() :
  print(f"score of {names} is {scores}")
  scorelist.append(scores)
average = sum(scorelist) / len(scorelist)
print(f"the average score is {average:.3f}")
print(f"the highest score is {max(scorelist)}")
print(f"the lowest score is {min(scorelist)}")