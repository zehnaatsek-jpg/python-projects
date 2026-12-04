seed = 5
def irand():
  global seed
  seed ^= (seed<<13)&0xffffff
  seed ^= (seed>>17)
  seed ^= (seed<<5)&0xffffff
  return float(seed)/((0xffffff))
# print(irand())

items = [((n%7)+1, ['B', 'O', '+', '*','T'][n%5]) for n in range(20)]
# print(items)
def shuffle(items):
  for i in range(len(items)):
    j = int(irand() * len(items))
    items[i], items[j] = items[j], items[i]
  return items
# print(shuffle(items))

def calculate_score(player):
  score = 0
  for card in player:
    score += card[0]
  return score

def display_cards(player):
  for i in range(len(player)):
    print(f"{i+1}. {player[i]}")

def game():
  print("="*45)
  print("WHOT GAME".center(43))
  print("="*45)
  shuffle(items)
  play_deck = []
  player1 = items[:5]
  player2 = items[5:10]
  market = items[10:]
  current_player = 0
  players = [player1, player2]
  player = players[current_player]
  while True:
    display_cards(player)

    try:
      choice = int(input(f"Player{current_player+1},choose a card 1-5: "))
    except ValueError:
      print("Invalid Input")
      continue
    if 1 <= choice <= len(player1):
      play_deck.append(player1.pop(choice-1))   
    else:
      print("Invlaid input ")
      continue
    break
  current_player = 1 - current_player
  player = players[current_player]

  while True:
    player = players[current_player]
    while True:
      print(f"\nCurrent card: {play_deck[-1]}")
      display_cards(player)
      try:
        choice = int(input(f"Player{current_player+1},choose a card 1-5(0 for market): "))
      except ValueError:
        print("Invalid Input")
        continue

      if choice == 0:
        if market:
          player.append(market.pop(-1))
          break
        else:
          print("The market is empty")
          score1 = calculate_score(player1)
          score2 = calculate_score(player2)

          print(f"Player1's remaining card total: {score1}")
          print(f"Player2's remaining card total: {score2}")

          if score1 < score2:
            print("Player1 wins!")
          elif score2 < score1:
            print("Player2 wins!")
          else:
            print("It is a draw")
          return
      elif 1 <= choice <= len(player):
        selected_card = player[choice - 1]
        if selected_card[0] == play_deck[-1][0] or selected_card[1] == play_deck[-1][1]:
          play_deck.append(player.pop(choice-1))
          break
        else:
          print("Card doesn't match. Go to the market.")
          if market:
            player.append(market.pop())
          else:
            print("The market is empty")
            break
      else:
        print("Invlaid input ")
        continue
    if len(player) == 0:
      print(f"Player{current_player+1} wins!")
      break
    current_player = 1 - current_player
game()