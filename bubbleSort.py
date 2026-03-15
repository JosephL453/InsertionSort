import time
from random import randint

# myList = [5,3,10,4,2,0]

# for i in range(0, len(myList)):
#     for j in range(i, len(myList)):
#         if (myList[j]<myList[i]):
#             myList[i],myList[j] = myList[j],myList[i]

# print(myList)

# for i in range(0, len(myList)):
#     min = 10000000
#     min_location = -1
#     for j in range(i, len(myList)):
#         if (myList[j] < min):
#             min_location = j
#             min = myList[j]
#             myList[i],myList[j] = myList[j],myList[i]

# print(myList)

# Use Insertion Sort to sort a list of words based on their length (shortest word first), not alphabetical order.
# Input: ["apple", "kiwi", "banana", "pie", "date"]

# word_List = ["apple", "kiwi", "banana", "pie", "date"]

# for i in range(0,len(word_List)):
#     for j in range(i, len(word_List)):
#         if len(word_List[j])<len(word_List[i]):
#             word_List[i],word_List[j] = word_List[j],word_List[i]

# print(word_List)

# Create a list of 1000 random numbers. Make a copy so both sort the same data.
# Measurement:
# Import time.
# Record start/end time for Bubble Sort on List A.
# Record start/end time for Insertion Sort on List B.

# myList1 = [randint(0,1000) for x in range(1000)]
# myList2 = [randint(0,1000) for x in range(1000)]

# start_time = time.time()
# for i in range(0, len(myList1)):
#     for j in range(i, len(myList1)):
#         if (myList1[j]<myList1[i]):
#             myList1[i],myList1[j] = myList1[j],myList1[i]
# end_time = time.time()

# print("Bubble Sort: " + str(end_time-start_time))

# start_time = time.time()
# for i in range(0, len(myList2)):
#     min = 10000000
#     min_location = -1
#     for j in range(i, len(myList2)):
#         if (myList2[j] < min):
#             min_location = j
#             min = myList2[j]
#             myList2[i],myList2[j] = myList2[j],myList2[i]
# end_time = time.time()

# print("Insertion Sort: " + str(end_time-start_time))

# Sort a list of integers based only on their last digit.
# Input: [15, 32, 59, 21, 48]
# Logic Hint (Give if needed):
# Use Bubble Sort or Insertion Sort.
# Comparison logic: Instead of a > b, check (a % 10) > (b % 10).
# Goal: The sorted order should be based on [5, 2, 9, 1, 8] -> Result: [21, 32, 15, 48, 59].

myList = [15, 32, 59, 21, 48]

for i in range(0, len(myList)):
    for j in range(i, len(myList)):
        if (myList[j]%10 < myList[i]%10):
            myList[i],myList[j] = myList[j],myList[i]

print(myList)