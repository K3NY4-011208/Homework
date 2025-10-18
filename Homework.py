#VARIABLES
#Integar
x = 5
y = -3

print(x - y)
print(x + y)
print (x * y)
print (x / y)
print (x // y)
print (x % y)
print (x ** y)

#Float

a = -7.6
b = 5.2

print(a - b)
print(a + b)
print (a * b)
print (a / b)
print (a ** b)

#String

Text1 = "This is fine to use for string"
Text2 = 'This is also fine to use for string'
Text3 = """This is also alright to use for string"""

#Boolean

Is_sunny = True
Is_Friday = False

print(5 > 7)
print(6==8)
print(20<=20)

#List

Mixed_L = ["plum",56,"blueberries", 7,  "Eraser", 10, "Pen", 30]

Mixed_L[4] = "Books" #Will replace "Eraser" with "Books"
Mixed_L.append("Pineapple") #Added to the end of the list
Mixed_L.insert(3, "Pencils") #Added in a specific position
Mixed_L.remove("plum") #Removed
Mixed_L.pop(5) #Removed by index

#Tuple

Mixed_T = ("plum",56,"blueberries", 7,  "Eraser", 10, "Pen", 30)

print(Mixed_T[4]) #This is indexing
print(Mixed_T[-5]) #This is also indexing
print (Mixed_T[2:9]) #This is slicing

#Dictionary

Mixed_D = {"Fruit 1":"plum", "No. Of Fruit 1": 56,"Fruit 2":"blueberries",
           "No. Of Fruit 2": 7, "Item 1": "Eraser","No. Of Item 1": 10, "Item 2": "Pen",
           "No. Of Item 2": 30}

Mixed_D["Total of No. Of Items"] = 103
Mixed_D["Fruit 1"] = "Apple"

#CONDITIONS

if Is_sunny == True and Is_Friday == True:
    print("You may go for the picnic" )
else:
    print("You should stay home")
