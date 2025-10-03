import random as rd
a=rd.randint(1,3)
print(a)

if a==1:
    proper_noun = input("Enter proper noun:")
    adjective = input("Enter adjective")
    color = input("Enter color")
    animal= input("Enter Animal")
    place= input("Enter place")
    adjective2= input("Enter adjective")
    magical_creature = input("Enter magical creature(plural)")
    adjective3= input("Enter adjective")
    magical_creature2=input("Enter magical creature")
    room=input("Enter room in a house")
    noun=input("Enter noun")
    noun2=input("Enter noun")
    noun3=input("Enter plural noun")
    adjective4=input("Enter adjective")
    noun4=input("Enter plural noun")
    number=input("Enter number")
    measure_of_time=input("Enter measure of time")
    verb=input("Enter verb ending in ing")
    adjective5=input("Enter adjective")
    noun5=input("Enter noun5")

    text1 = f"""Dear {proper_noun}, I am writing to you from a {adjective} castle in an enchanted forest. I found myself here one day after going for a ride 
    on a {color} {animal} in {place}. There are {adjective} {magical_creature} and {adjective} {magical_creature} here! In the {room}
    there is a pool full of {noun}. I fall asleep each night on a {noun} of {noun} and dream of {adjective} {noun}. It feels as though
    I have lived here for {number} {measure_of_time}. I hope one day you can visit, although the only way to get here now is {verb} on a {adjective} {noun}!!"""

    print(text1)

elif a==2:
    Number= input("Enter number")
    measure_of_time= input("Enter measur of time")
    mode_of_transportation=input("Enter mode of transportation")
    Adjective=input("Enter adjective")
    Adjective2= input("Enter adjective")
    Noun=input("Enter noun")
    Color=input("Enter color")
    part_of_the_body=input("Enter part of the body")

    text2=f"""It was about {Number} {measure_of_time} ago when I arrived at the hospital in a {mode_of_transportation}.
    The hospital is a/an {Adjective} place, there are a lot of {Adjective2} {Noun} here. 
    There are nurses here who have {Color} {part_of_the_body}. """
    print(text2)
elif a==3:
    proper_noun=input("Enter proper noun(Person's name)")
    noun=input("Enter noun")
    adjective=input("Enter adjective (feeling)" )
    verb=input("Enter verb")
    adjective2=input("Enter adjective(feeling)")
    animal=input("Enter animal")
        
    text3=f"""This weekend I am going camping with {proper_noun}. I packed my lantern, sleeping bag, and {noun}. 
    I am so {adjective} to {verb} in a tent. I am {adjective2} we might see an {animal}, I hear they're kind of dangerous. """
    
    print(text3)