# Write your code here :-)
import time
import random
from adafruit_circuitplayground import cp

time_limit = 5.0
score = 0
"""
    Vuon's Contribution:
    Justification- I created the update_score function to manage the player's score and LED feedback during the game. The game score variable
    stores the score, and the constructor sets it to zero at the beginning. I used if-else statements to check the player's response.
    If the response is correct, the score increases by one, the LEDs turn green, and the reaction time and current score are displayed.
    Otherwise, the LEDs turn red, and the program displays the final score.

    Self-Evaluation- I believe I deserve 85 out of 100 points based on my contribution to this project. I completed my assigned responsibilities
    by developing the score management and LED feedback system while applying Python concepts learned in ME30, including functions and conditional
    statements. My contribution helps players track their performance and recieve immediate feedbakc throughout the game. Although I completed
    my assigned part, I believe there is still room for improvement in my programming skills and the efficiency of my code.
    """
def update_score(correct, reaction_time):
    global score

    if correct:
        score += 1
        cp.pixels.fill((0, 255, 0))

        print("Reaction Time:", reaction_time, "seconds")
        print("Current Score:", score)

    else:
        cp.pixels.fill((255, 0, 0))

        print("Game Over")
        print("Final Score:", score)

"""


"""
# Shake sensitivity:
# Lower number = easier to trigger
## Nick's Contribution

# This value controls how much movement is required to detect "Shake It."
# A lower number makes the accelerometer more sensitive.
# If the number is too low, normal movement may accidentally trigger a shake.
SHAKE_THRESHOLD = 20


# Turn off all CPX NeoPixel lights before detecting player input.
# This gives the device a clear starting state.
cp.pixels.fill((0, 0, 0))


# Calibrate the light sensor when the program begins.
# Keep the light sensor uncovered during startup.
# Keep the light sensor uncovered during startup and in a fairly lit room.
# If the room is too dark, the sensor may not calibrate correctly.
print("Keep the light sensor uncovered...")

# Give the player two seconds to uncover the sensor before calibration starts.
time.sleep(2)


# This variable stores the total of all light sensor readings.
light_total = 0


# Take 20 light readings to determine the room's normal light level.
# Multiple readings are more dependable than using only one reading.
for reading in range(20):

    # Add the current light reading to the running total.
    light_total = light_total + cp.light

    # Wait briefly between readings.
    time.sleep(0.05)


# Calculate the average uncovered light level.
normal_light = light_total / 20

# Cover It is detected when the light falls below
# 35% of the normal uncovered light level.

# "Cover It" is detected when the light falls below 35% of the normal
# uncovered light level.
#
# Using a percentage allows the program to adjust to different rooms
# instead of depending on one fixed light value.
#
# The value 35% was selected so that placing a hand over the sensor
# triggers the action without requiring the sensor to become completely dark.
COVER_THRESHOLD = normal_light * 0.35


# Display the calibration information in the serial console.
# These values are useful when testing or adjusting the sensor.
print("Normal light level:", normal_light)
print("Cover threshold:", COVER_THRESHOLD)
print("Module 2 is ready.")



def detect_player_action():
    """Check the CPX inputs and return the detected action."""

    # Button A represents Bop It
    # Button A represents Bop It.
    # If Button A is being pressed, return the word "bop."
    if cp.button_a:
        return "bop"

    # Button B represents Press It
    # Button B represents Press It.
    # This condition is checked only when Button A is not pressed.
    elif cp.button_b:
        return "press"

    # Accelerometer represents Shake It
    # The CPX accelerometer represents Shake It.
    # SHAKE_THRESHOLD controls the amount of movement needed.
    elif cp.shake(shake_threshold=SHAKE_THRESHOLD):
        return "shake"

    # Light sensor represents Cover It
    # The light sensor represents Cover It.
    # If the current light level is below the calibrated threshold,
    # the program determines that the player covered the sensor.
    elif cp.light < COVER_THRESHOLD:
        return "cover"

    # No action has been detected
    # Return None when the player has not performed an action.
    # This allows the rest of the program to continue waiting.
    else:
        return None



def wait_for_release(action):
    """Prevent one action from being counted multiple times."""

    # If the player pressed Button A, wait until it is released.
    # This prevents one long button press from being counted repeatedly.
    if action == "bop":
        while cp.button_a:
            time.sleep(0.01)

    # If the player pressed Button B, wait until it is released.
    elif action == "press":
        while cp.button_b:
            time.sleep(0.01)

    # If the player covered the light sensor, wait until it is uncovered.
    elif action == "cover":
        while cp.light < COVER_THRESHOLD:
            time.sleep(0.01)



def check_player_action(current_command, time_limit=3.0):
    """
    Wait for the player to respond.
    """

    # Record the exact time when the command begins.
    # time.monotonic() is useful for measuring elapsed time.
    starting_time = time.monotonic()

    # Continue checking for an action until the time limit is reached.
    while time.monotonic() - starting_time < time_limit:

        # Call the input-detection function to check all CPX inputs.
        player_action = detect_player_action()

        # Continue only when an actual player action was detected.
        if player_action is not None:

            # Calculate how many seconds the player took to respond.
            reaction_time = time.monotonic() - starting_time

            # Treat the action as no response if it occurred after
            # the allowed time limit.
            if reaction_time >= time_limit:
                return False, "No Response", time_limit

            # Compare the detected action with the current game command.
            # The result will be True if they match and False if they do not.
            correct = player_action == current_command

            # Return all three results to the main game controller.
            return correct, player_action, reaction_time

        # Pause briefly before checking the inputs again.
        # This avoids making the loop run unnecessarily fast.
        time.sleep(0.01)

    # Nothing was detected before the time limit
    # This section runs when no action is detected before time expires.
    print("Command:", current_command)
    print("Player action: No Response")
    print("Correct: False")

    # Return a failed result, the no-response message, and the full time limit.
    return False, "No Response", time_limit

"""
    Louis' Contribution:
    Justification- I created a dictionary containing all the command sounds and associating them with their respective .wav audio
    files so I could reference them with the function play_command. The purpose of play_command is to play the audio file correlating
    with the command input. Then, I wrote the main game loop that ties all our contributions together, consisting of a while loop that
    initializes the game, randomly selects a command, plays the audio file associated with it, then checks for player response by unpacking
    the tuple check_player_action(current_command, time_limit) to pull the correct, player_action, and reaction_time values. Then it uses that
    data to update the score using Vuon's function, and if correct is False, then the while loop ends and the game shuts down, reporting
    Final Score.

    Self-Evaluation- I recognize that while our program does work and fits within the memory constraints of the CPX board, I could have gone
    further in utilizing classes and objects in our program. I could have written a class and an object for the audio commands, but that
    requirement slipped my mind. For that, I feel that my contribution deserves an 85/100, because while we didn't meet every objective of the
    project, we met many while creating a fun, fast-paced game that works as intended. My game loop logic was solid, tying together each
    contribution to execute the game repeatedly and consistently. There's a lot of room for improvement, I'll definitely play around with the CPX
    more in the future!

"""
commands = ["shake", "bop", "cover", "press"]
command_sounds = {
    "shake": "Shake it.wav",
    "bop": "Bop it.wav",
    "cover": "Cover it.wav",
    "press": "Press it.wav"
}

def play_command(command):
    filename = command_sounds[command]
    cp.play_file(filename)

#GAME INITIALIZATION
print("Press Button A to start!")

# Wait for Button A to be pressed.
while not cp.button_a:
    time.sleep(0.01)

# Wait for release so the start press isn't counted as Bop It.
while cp.button_a:
    time.sleep(0.01)

#MAIN GAME LOOP
while True:
    cp.pixels.fill((0, 0, 0))

    # Louis: select and announce the command.
    current_command = random.choice(commands)
    play_command(current_command)

    # Nick: time and evaluate the response.
    correct, player_action, reaction_time = check_player_action(
        current_command, time_limit
    )

    # Vuon: update the score and show feedback.
    update_score(correct, reaction_time)

    if not correct:
        break

    time.sleep(0.3)              # Show green feedback
    cp.pixels.fill((0, 0, 0))    # Turn LEDs off before checking light
    time.sleep(0.05)             # Allow the sensor to settle

    wait_for_release(player_action)
    time.sleep(0.1)
