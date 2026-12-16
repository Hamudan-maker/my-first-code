total = input("What is the total amount? ")
people = input("How many people are splitting? ")
each_share = (int(total) / int(people))
print("Each person pays:" + str(each_share))