from gpiozero import LED, Button
from time import sleep
import random

led = LED(4)
right_button = Button(15, bounce_time=0.1)
left_button = Button(14, bounce_time=0.1)

left_name = input('Please enter the name of player 1: ')
right_name = input('Please enter the name of player 2: ')

player1_score = 0
player2_score = 0

led_state = False
round_over = False


def pressed(button):
    global player1_score, player2_score, led_state, round_over

    if round_over:
        return

    if button.pin.number == 14:
        if led_state:
            print(left_name + " pressed first!")
            player1_score += 1
        else:
            print(left_name + " pressed too early!")
            player1_score -= 1

    elif button.pin.number == 15:
        if led_state:
            print(right_name + " pressed first!")
            player2_score += 1
        else:
            print(right_name + " pressed too early!")
            player2_score -= 1

    led.off()
    led_state = False
    round_over = True

    print("Score:", left_name, player1_score, "-", right_name, player2_score)

    if player1_score == 5:
        print(left_name + " wins!")
        exit()

    if player2_score == 5:
        print(right_name + " wins!")
        exit()


right_button.when_pressed = pressed
left_button.when_pressed = pressed


while player1_score < 5 and player2_score < 5:

    round_over = False
    led_state = False

    delay = random.randrange(2, 9)
    sleep(delay)

    led.on()
    led_state = True

    while not round_over:
        sleep(0.01)