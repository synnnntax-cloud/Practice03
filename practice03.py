"Exercise 1"
#Create a tuple containing names of your sisters and your brothers 
brothers = ('John', 'Jack', 'Alex')
sisters = ('Samantha', 'Lily', 'Lucia')
#Join brothers and sisters tuples and assign it to siblings
siblings = brothers + sisters 
print(siblings)
#Count siblings
print(len(siblings))

#Modify the siblings tuple and add the name of your father and mother and assign it to family_members
family_members = list(siblings)
family_members[0] = 'Father'
family_members[1] = 'Mother'
family_members = tuple(family_members)
print(family_members)

"Exercise 2"
#Unpack siblings and parents from family_members
family_member = ('Father', 'Mother', 'Alex', 'Samantha', 'Lily', 'Lucia')
siblings = family_member[2::]
parents = family_members[0:2]
print(siblings)
print(parents)

#Create fruits, vegetables and animal products tuples. 
#Join the three tuples and assign it to a variable called food_stuff_tp.
fruits = ('banana', 'orange', 'mango', 'lemon')
vegetables = ('Tomato', 'Potato', 'Cabbage', 'Onion', 'Carrot')
animal_products = ('milk', 'meat', 'butter', 'yogurt')
food_stuff_tp = fruits + vegetables + animal_products
print(food_stuff_tp)
#Change the about food_stuff_tp tuple to a food_stuff_lt list
food_stuff_lt = list(food_stuff_tp)
print(food_stuff_lt)
#Slice out the middle item or items from the food_stuff_tp tuple or food_stuff_lt list.
middle_items = food_stuff_tp[6:7]
print(middle_items)
#Slice out the first three items and the last three items from food_stuff_lt list
first_3_items = food_stuff_tp[0:3] 
print(first_3_items)
last_3_items = food_stuff_tp[-3:]
print(last_3_items)
#Delete the food_stuff_tp tuple completely
del food_stuff_tp
#Check if 'Estonia' is a nordic country
nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')
print("Check if Estonia is a nordic country:" ,'Estonia' in nordic_countries)
#Check if 'Iceland' is a nordic country
print("Check if Iceland is a nordic country:" ,'Iceland' in nordic_countries)
