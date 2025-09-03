print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
option1=input('you are at a intersection?.'
              'Where do you want to go? enter "left" or "right.\n"').lower()

if option1 == "left":
   option2=input('you have come to a lake what you would like to do,'
                 'type "wait" for a boat or "swim.\n"').lower()
   if option2 == "wait":
       option3 = input('you have reached the island now what you want to do'
                       '.which door you want to open "red","yellow","blue.\n"').lower()
       if option3 =="blue":
           print("woah !!! hooray you did it you won the game!!! ")
       elif option3 =="red":
           print("you are burned to a crisp, gone poof")
       elif option3 =="yellow":
           print("YOU are dead eaten by hungry rats!!! "
                 "haa ha ha they got their food they were starving ")
       else:
           print("game over wrong word")
   elif option2=="swim":
      print("you got eaten by a great white shark")
   else:
      print("you entered a wrong word game over")
# continue the game
elif option1=="right":
      print("you choose wrong path you got dropped in a cliff")
else:
   print("you entered a wrong word game over")