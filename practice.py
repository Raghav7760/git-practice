# Exercise 2. Perform List Manipulation
# def list_manu(list):
#     print('the orginal list entered is:', list)

#     list[1] = 200
#     print(f"addedd 200 at 2nd idx {list}")
#     list.append(600)
#     print(f"The 600 appended at the end {list}")
#     list.insert(2,300)
#     print(f"addedd 300 at 3rd indx {list}")
#     list.remove(600)
#     print(f"removed 600 from the last {list}")
#     list.remove(list[0])
#     print(list)   
# list_manu([100,50,400,500])

#xercise 3. Sum and Average of All Numbers in a List
# list = [10,20,30,40,50]
# sum =0
# for i in list:
#     sum = sum + i
# print(f"the toatl sum of all list ele is: {sum}")

# avg = sum/len(list)
# print(f"the avg of list ele is {avg}")

#Exercise 4. Find Maximum and Minimum from List
# list = [45,12,89,2,67]
# print(max(list))
# print(min(list))

#Exercise 5. Calculate the Product of All Elements
# list = [2,3,5,7]
# prod = 1
# for i in list:
#     prod *= i
# print(f"the mulitple of ele in list is: {prod}") 

#Exercise 6. Count Even and Odd Numbers
# list = [10,21,4,45,66,93,11]
# even_no =0
# odd_no =0
# for x in list:
#     if(x % 2 == 0):
#         even_no += 1
#     else: odd_no += 1
# print("the even no from the list is:",even_no ) 
# print("the odd no from the list is:",odd_no ) 



#Exercise 7. Reverse a List
# list = [100,200,300,400,500]
# print(list[::-1])

#Exercise 8. Sort a List of Numbers
# list = [56,12,89,3,22]
# list.sort()
# print(list)

#Exercise 9. Create a Copy of a List
# list = ['apple', 'bannan','cherry']
# copy1 = list.copy()
# copy1.append("Data")
# print(copy1)

#Exercise 10. Combine Two Lists
# list1 = ['phy', 'chem']
# list2 = ['maths','bi']
# print(list1 + list2)

#Exercise 11. List Slicing: Extract Middle Elements
# list = [10,20,30,40,50,60,70]
# print(list[2:5])


# extract middle ele where input is Taken from the user
# numbers = list(map(int, input("Enter list elements separated by space: ").split()))

# # Extract the middle three elements
# middle = len(numbers) // 2

# result = numbers[middle - 1:middle + 2]

# # Display the result
# print("Middle three elements:", result)

