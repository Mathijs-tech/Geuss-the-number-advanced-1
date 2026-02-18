import random
choices = ["hard", "normal"]
choices2 = ["yes", "no"]
play = True
while play == True:
  level= input(f"Choose a level {choices}:  ").lower()
  while level not in choices:
    level = input(f"Choose between {choices}:  ")

  Attempts = 1
  computersnumber = random.randint (1, 50)
  print("Geuss the random number!")
  Number =int(input("Type a number between 1 and 50:  "))

  while Number != computersnumber and level == "normal":
    if Number > computersnumber:
      Number= int(input("Incorrect, choose a lower number:  "))
      Attempts += 1
    elif Number < computersnumber:
      Number= int(input("Incorrect, choose a higher number:  "))
      Attempts += 1

  while Number != computersnumber and level == "hard":
    difference = abs(Number - computersnumber)
    if difference <= 3:
      print("You are superhot!")
    elif difference <= 7:
      print("You are hot")
    elif difference <= 10:
      print("You are warm")
    elif difference <= 20:
      print("You are lukewarm")
    elif difference <= 30:
      print("You are cold")
    else:
      print("You are icekold!")
    Attempts+=1
    Number=int(input("Try a new number:  "))

  print("Congratulations! You won.")
  print(f"Attempts: {Attempts}")

  play = input(f"Do you want to play again? {choices2}:  ").lower()
  while play not in choices2:
    play = input(f"Type between {choices2}:  ").lower()
  if play == "yes":
    play = True
  elif play == "no":
    play = False
  if play == False:
    print("Thanks for playing")
