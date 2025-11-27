import os
import random
os.system ("cls")

#1. Gör ett program som väntar på att användaren bara matar in bara siffror
game_one=True
while game_one:
    digit=input("Program 1\n\nSkriv siffror, INTE bokstäver:\n(för att avsluta skriver du 'q')\n\nSiffror: ")
    if digit.lower() == "q":  
        game_one = False
        print("Avslutar...")
    elif digit.isdigit():  
        print("Rätt!")
    else:  
        print("Fel!")
    
#2. Gör ett litet högsta/lägsta talet spel som du kan avsluta med ‘q’ men som du också kan skriva siffor
import random

print("""                  Program 2
      Välkommen till Högre/Lägre talet spelet! \n
      **Du ska gissa om det nästkommande talet kommer vara högre eller lägre än det nuvaranade numret** \n
      Skriv q när som helst under spelet för att avsluta.""")
game_two=True
game_on=True

while game_two:
    if game_on: 
        number1=random.randint(1,13)
    else:
        number1 = number2

    print(f"\nNuvarande nummer: {number1}")
    guess=input("Är nästa nummer högre eller lägre? (h/l)")
    
    if guess=="q":
        game_two=False
        exit()
    
    number2 = random.randint(1,13)

    if guess == "h": 
        if number2 >= number1:
            print(f"\nRätt, nästa nummer var {number2}")    
        else:
            print(f"\nFel, nästa nummer var {number2}")


    elif guess == 'l':
        if number2 <= number1:
            print(f"Rätt, nästa nummer var {number2}")
        else:
            print(f"Fel, nästa nummer var {number2}")

    else:   
        print("Fel")

    game_on = False
    
# 3. Skriv ut en viss längd av ett ord (word[:10])
game_three=True
print("Program 3")
word3="\nHej hur är läget"
while game_three:
    print(word3[:11])
    quit=input("Tryck enter för att se igen, skriv 'q' för att avsluta. ")
    if quit=='q':
        game_three=False


# 4. Gör ett program som kapar ord om det är för långt 
#    - gör så det läggs till “...” om ordet är för långt.

game_four=True
print("Program 4")
while game_four:
    word4=input("\nSkriv en mening som kapas efter den 15:de karaktären, (skriv 'q' för att avsluta): ")
    print(f"{word4[:15]}...")


# 5. Extra: Använd minst två olika metoder ovan i ett eget program. En av metoderna måste vara upper eller lower.

