
import random

class Player:
    def __init__(self):
        self.hand = []
        self.numWins = 0
    
    def getWins(self):
        return self.numWins
    
    def createHand(self):
         for _ in range(0, 2):
            self.hand.append(Card())

    def printHand(self):
        if self.hand == []:
            print("You have no cards")
        else:
            print("You have the cards:")
            for i in self.hand:
                if i.rank == 'T':
                    print(f"The Ten of {i.suit} which has value of 10")
                else:
                    print(i)
    
    def viewHand(self): #Modify to return a tuple for each card in self.hand
        return self.hand

    def clearHand(self):
        self.hand.clear()

    def defineAce(): #To complete
        return None

class Card:
    def __init__(self):
        self.suit = random.choice(suitList) #Take random function here
        self.rank = random.choice(rankList) #Take random card from dict
        self.value = rankDict[self.rank]
    def __str__(self):
        if self.rank in expandedNames:
            return f"The {expandedNames[self.rank]} of {self.suit} which has value of {self.value}"
        return f"The {self.rank} of {self.suit} which has value of {self.value}"
    
    def showCard(self):
        return {self.suit, self.rank}
    
    def changeVal(self, newVal):
        if self.rank == 'A':
            self.value = newVal
        else:
            print("Error: card is not an Ace so value is not changeable")

suitList = ["Spades", "Diamonds", "Hearts", "Clubs"]

rankList = ['A', '2', '3', '4', '5', '6', '7', '8', '9', 'T', 'J', 'Q', 'K']

expandedNames = {'A' : "Ace", 'J' : "Jack", 'Q' : "Queen", 'K' : "King"}

rankDict = {'A' : 1, #NOTe change to a function that checks the player's hand
             '2' : 2, '3' : 3, '4' : 4, '5' : 5, '6' : 6, '7' : 7, '8' : 8,
            '9' : 9, 'T' : 10, 'J' : 10, 'Q' : 10, 'K' : 10
            }

def begin(player):
    player.createHand()
    player.printHand()
    #dealer.printOneCard()

def newGame():
    userInput = input("Start Game? (Y/N)")
    if userInput.upper() == "Y" or userInput.upper() == "YES":
        print("Starting...")
        return True
    return False

def gameLoop():
    player = Player()
    while newGame():
        begin(player)
    del player
    return True

while True:
    if gameLoop() == True:
        break

#newPlayer = Player()
#newCard = Card()
#newPlayer.createHand()
#newPlayer.printHand()
#print("Hello, World! Number of wins: ", newPlayer.getWins())
