#creat the two sets of two guest lists
set1 = {'a','b','c','d','e'}
set2 = {'b','d','v','x','y','z'}
#find union of 2 sets
union = set1.union(set2)
#converting sets into list
#to find total guests to be invited in party

total_guests = list(union)

print('total guest to be invited in party are',
len(total_guests))

print('guest List :',total_guests)