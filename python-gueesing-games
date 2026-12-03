# scoring system
# easy: starting score 10 (-2 for each wrong answer)
# medium: 50 (-5)
# hard 100 (-10)
# display final score after the game finishes
# add difficulty:
# easy: 5 tries, range 1-10
# medium 4 tries range 1-20
# hard 3 tries range 1-50
import random
while True:
  print('Welcome to the guessing game')
  difficulty = input('Add Dificulty (easy,medium,hard): ').lower()
  if difficulty == 'easy':
    secret = random.randint(1,10)
    chances = 5
    score = 10
    deduction = 2
  elif difficulty == 'medium':
    secret = random.randint(1,20)
    chances = 4
    score = 50
    deduction = 5
  elif difficulty == 'hard':
    secret = random.randint(1,50)
    chances = 3
    score = 100
    deduction = 10
  else:
    print('Invalid Difficulty,Try Again')
    continue
  while chances>0:
    guess = int(input('Enter your guess: '))
    if secret == guess:
      print('You are right')
      break
    elif secret > guess:
      print('Your guess is too low')
      chances -= 1
      score -= deduction
      if chances>0:
        print('Tries left:',chances)
      else:
        print('Game over!!! No more tries')
        print('The correct answer was',secret)
    else:
      print('Your guess is too high')
      chances -= 1
      score -= deduction
      if chances>0:
        print('Tries left:',chances)
      else:
        print('Game over!!! No more tries')
        print('The correct answer was',secret)
  print('Your Final scores: ',score)
  replay = input('Do You want To play again(Yes/No): ').lower()
  if replay == 'yes':
    continue
  if replay == 'no':
    print('Good Bye!')
    break
  else:
    print('Invlalid input')
    break
