# 1. Input Collection: Get the player's name
player_name = input("Enter the player's name: ")

# 2. Numeric Input Processing: Get games played and convert to integer
games_played = int(input("Enter the number of games played: "))

# 3. Score Data Entry: Get total score and convert to integer
total_score = int(input("Enter the total score achieved: "))

# 4. Computation: Calculate the average score
# Formula: average = total_score / games_played
average_score = total_score / games_played

# 5. Output Display: Present results in the specified format
print(f"\nPlayer: {player_name}")
print(f"Games Played: {games_played}")
print(f"Total Score: {total_score}")
print(f"Average Score: {average_score:.2f}")