# motorcycles = ['honda', 'yamaha', 'suzuki']
# print(motorcycles)

# #changing an element in a list
# motorcycles[0] = 'ducati'
# print(motorcycles)

# #adding elements to a list
# motorcycles.append('bmw')
# print(motorcycles)

# motorcycles1 = []

# motorcycles1.append('honda')
# motorcycles1.append('yamaha')
# motorcycles1.append('suzuki')
# print(motorcycles1)

# motorcycles1.insert(0, 'ducati')
# print(motorcycles1)

# #deleting elements from a list
# del motorcycles1[1]
# print(motorcycles1)


#Removing an Item Using the pop() Method
# popped_motocycle = motorcycles1.pop()
# print(popped_motocycle)

# last_owned = motorcycles1.pop()
# print(f'The last mototcycle i owned was a {last_owned}')

# #Popping Items from Any Position in a List
# last_owned = motorcycles1.pop(2)
# print(f'The first motorcycle i onwned was {last_owned}')

# #Removing an Item by Value
# print(motorcycles1)
# motorcycles1.remove('ducati')
# print(motorcycles1)

# motorcycles = ['honda', 'yamaha', 'suzuki', 'ducati']
# print(motorcycles)

# too_expensive = 'ducati'
# motorcycles.remove(too_expensive)
# print(motorcycles)
# print(f'\nA {too_expensive.title()} is too expensive for me.')

#Avoiding Index Errors When Working with Lists

motorcycles = ['honda', 'yamaha', 'suzuki']
# print(motorcycles[3])

#accessing last item
print(motorcycles[-1])