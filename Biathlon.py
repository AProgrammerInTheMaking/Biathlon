# Hit, Miss, closed
import random

target_hit_chance = []
targets_hit = [0, 0, 0, 0, 0]



def target_init(list):
    for x in range(5):
        max_value = 0.8
        min_value = 0.3
        random_value = random.random()
        random_value_scaled = random_value * (max_value - min_value) + min_value
        list.append(random_value_scaled)
    
    return list

def user_input():
    try:
        print("Which target?")
        user = input("> ")
        if int(user) >= 0 and int(user) < 5:
            return int(user)
        else:
            print("A target between 0 and 4")
            return user_input()
    except ValueError:
        print("That is not a number")
        return user_input()

def check_target_hit(user, target_chance_list):    
    number = random.random()
    if number > target_chance_list[user]:
        if targets_hit[user] == 1:
            print("Hit on closed target!")
        else:
            targets_hit[user] = 1
            print("hit")
    elif number < target_chance_list[user]:
        print("Missed!")

def draw_board(targets_hit):
    draw_board = []
    for item in targets_hit:
        if item == 0:
            draw_board.append('*')
        else:
            draw_board.append('0')
    print(draw_board)
            


target_hit_chance = target_init(target_hit_chance)
run = True
while run:
    draw_board(targets_hit)
    user = user_input()
    check_target_hit(user, target_hit_chance)

    if all(item == 1 for item in targets_hit):
        art = r"""
                             
             .--'       `-.
           /              `
          /   _    _   \    \
         |   (o)  (o)   |     |
         |     /\/\     |     |
         |   \_/  \_/   |     |
         |     ____     |     |
          \   /::::\   /     /
           `\ \::::/ /'    .'
             `.`\::/.'   .'
               `-.___.-'
                 /   \
        __..--""/     \`""--..__
   _.-""      .'.       `,      `"-._
  /          /   \        `\         \
 |          |     |         |         |
 |          |     |         |         |
 |          |     |         |         |
  \        /       \       /         /
   `-.__.-'         `-._.-' `-.__.-'

        """
        print(art)
        run = False
