print("HELLO I AM AI BOT. WHATS YOUR NAME?")
name=input()
print(f" NICE TO MEET YOU {name}")
print(" HOW ARE YOU FEELING TODAY? (GOOD/BAD):")
mood=input().lower()
if mood == "good":
    print("I AM GLAD TO HEAR THAT!")
elif mood == "bad":
    print("I AM SORRY TO HEAR THAT.HOPE THINGS GET BETTER SOON.")
else:
    print("I SEE.SOMETIMES ITS HARD TO PUT FEELINGS INTO WORDS.")
    print(f" IT WAS NICE CHATTING WITH YOU. {name} GOODBYE!")