import random

m_players = 4
room = []
players = {}
scores = {}

#Roles in the game and the points 
roles = ["Raja", "Mantri", "Chor", "Sipahi"]
points = {
    "Raja": 1000,
    "Mantri": 800,
    "Sipahi": 500,
    "Chor": 0
}

#Checking for the players
def join(player_name):
    if player_name in room:
        print(f" {player_name} already joined.")
        return False

    if len(room) >= m_players:
        print(f" {player_name} could not join as room is already full.")
        return False

    room.append(player_name)
    print(f" {player_name} joined the room !!")
    return True

def initialize_scores():
    for player in room:
        scores[player] = 0

def assign_roles():
    shuffled_roles = random.sample(roles, m_players)

    players.clear()  # clear previous round roles

    for i in range(m_players):
        player = room[i]
        role = shuffled_roles[i]

        players[player] = role
        scores[player] += points[role]


def guess():
    for i in players:
        if players[i] == "Mantri":
            mantri = i   
    
    for j in players:
        if players[j] == "Chor":
            chor = j
    
    while True:
        print(f"\n Players in the room : {', '.join(room)}")
        guess = input(f"\n {mantri} is the Mantri and will take a guess: ").strip()
        if guess == chor:
            print("\n Correct Guess!! You have caught the chor. ")
            return True
        else:
            print(f"\n Wrong Guess. {chor} was the chor")
            return False
        
def calculate_score(correct):
    if correct:
        print("\n Mantri guessed correctly !!")
    else:
        print("\n Mantri guessed wrong. Chor steals points.")

        stolen = 0
        for player in players:
            if players[player] in ["Mantri", "Sipahi"]:
                stolen += scores[player]
                scores[player] = 0

        for player in players:
            if players[player] == "Chor":
                scores[player] += stolen


def reveal():
    print("\n Roles this round:")
    for player in players:
        print(f" {player} -> {players[player]}")

    print("\n Total Scores:")
    for player in scores:
        print(f" {player} : {scores[player]}")
        
def main():
    print("\n Welcome to the Raja-Mantri-Chor-Sipahi Game !!! ")
    print("Type player names to join in the room")
    print("Once 4 players have joined, type 'start' to START game \n")

    #Room Management and Game Start
    while True:
        name_input = input(">> ").strip()

        if name_input.lower() == "start":
            rounds = int(input("\n Enter the number of rounds to play: "))
            if len(room) < m_players:
                print(f" Cannot start the game as only {len(room)} players joined in the room.")
                continue
            print("\n Game started!\n")
            break

        join(name_input)
    initialize_scores()
    for i in range(rounds):
        
        assign_roles()
        
        #Role Viewer only 1 can see at a time 
        print("\n Role Distribution ")
        for player_name in room:
            input(f"\n {player_name}, press Enter to view your role ")
            print(f" {player_name} your role is = {players[player_name]}")
            input(" Press Enter to continue..")
            print("\n" * 30)

        #Mantri tries to guess
        print(" Guess Phase \n")
        check = guess()

        calculate_score(check)
        reveal()
main()