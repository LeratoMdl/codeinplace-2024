"""Breakout game program. Player bounces ball off a paddle,  with the aim of hitting a brick and then  removing it
from a grid."""

from graphics import Canvas
import time
import random

CANVAS_WIDTH = 500
CANVAS_HEIGHT = 600
PADDLE_Y = CANVAS_HEIGHT - 30
PADDLE_WIDTH = 80
PADDLE_HEIGHT = 15
BALL_RADIUS = 10
BRICK_GAP = 5
BRICK_WIDTH = (CANVAS_WIDTH - BRICK_GAP * 9) / 10
BRICK_HEIGHT = 10
N_BRICKS = 10
TOTAL_BRICKS = N_BRICKS ** 2
NUM_ROUNDS = 3
RESET_SCORE = 0
DELAY = 0.01


def main():
    # setup objects and define variables that will be needed.
    canvas = Canvas(CANVAS_WIDTH, CANVAS_HEIGHT, "Breakout")
    bricks = create_bricks(canvas)
    ball = create_ball(canvas)
    paddle = create_paddle(canvas)
    rand_change_xy = random.randint(5, 10)
    change_x = rand_change_xy
    change_y = rand_change_xy
    num_bricks = len(bricks)
    num_turn = NUM_ROUNDS
    red_bricks = bricks[:20]
    orange_bricks = bricks[20:40]
    yellow_bricks = bricks[40:60]
    green_bricks = bricks[60:80]
    cyan_bricks = bricks[80:]
    brick_points = 0
    points_scored = RESET_SCORE
    current_score = RESET_SCORE
    round_num = 0


    # game loop
    while True:
        left_x = canvas.get_left_x(ball)
        top_y = canvas.get_top_y(ball)       
        change_x, change_y = my_func(canvas, ball, left_x, top_y, change_x, change_y)
        
        canvas.move(ball, change_x, change_y)
        canvas.update()
        
        time.sleep(DELAY)
        
        mouse_x = canvas.get_mouse_x()
        if mouse_x + PADDLE_WIDTH > CANVAS_WIDTH:
            mouse_x = CANVAS_WIDTH - PADDLE_WIDTH
        if mouse_x < 0:
            mouse_x = 0
        mouse_y = PADDLE_Y
        canvas.moveto(paddle, mouse_x, mouse_y)
        time.sleep(DELAY)
        
        current_score = reset_score(top_y, current_score, num_turn)
        num_turn = update_num_turn(top_y, num_turn)
        if num_turn == 0:
            game_over(canvas, num_bricks, current_score, points_scored)
            break
        
        colliding_list = get_colliding_list(canvas, ball)
        colliders = get_colliding_object(canvas, ball)
        if colliding_list is not None and colliders is not None:
            
            if colliders in colliding_list:
                change_y = -change_y
            if colliders in bricks and colliders in colliding_list:
                brick_points = get_brick_points(colliders, brick_points, red_bricks, orange_bricks, yellow_bricks,
                                                green_bricks, cyan_bricks)
                current_score += brick_points
                print("current score ", current_score)
                points_scored = update_points_scored(points_scored, brick_points)
                canvas.delete(colliders)
                change_y = +change_y
                num_bricks = calculate_num_bricks(num_bricks)
                if num_bricks == 0:
                    reset_ball_to_center(canvas, ball)
                    game_won(canvas, num_turn, current_score, points_scored, round_num)
                    break

    canvas.mainloop()


def game_won(canvas, num_turn, current_score, points_scored, round_num):
    """Displays performance feedback when user wins."""
    # Determine round number.
    if num_turn == 3:
        round_num = 1
    elif num_turn == 2:
        round_num = 2
    elif num_turn == 1:
        round_num = 3

    # show feedback.
    canvas.create_text(130, 60, font_size = 35, text = "You Win!")
    canvas.create_text(130, 120, font_size = 20, text = "Rounds Played: ")
    canvas.create_text(330, 120, font_size = 20, text = str(round_num), color = "red")
    canvas.create_text(130, 170, font_size = 20, text = "Current Score: ")
    canvas.create_text(330, 170, font_size = 20, text = str(current_score), color = "red")
    canvas.create_text(130, 220, font_size = 20, text = "Total Score: ")
    canvas.create_text(330, 220, font_size = 20, text = str(points_scored), color = "red")


def game_over(canvas, num_bricks, current_score, points_scored):
    """Displays performance feedback when user looses."""
    canvas.create_text(130, 340, font_size=35, text="Game Over!")
    canvas.create_text(130, 395, font_size=25, text="Bricks Removed: ")
    canvas.create_text(380, 395, font_size=25, text=str(TOTAL_BRICKS - num_bricks), color="red")
    canvas.create_text(130, 435, font_size=25, text="Current Score: ")
    canvas.create_text(380, 435, font_size=25, text=str(current_score), color="red")
    canvas.create_text(130, 485, font_size=25, text="Total Score: ")
    canvas.create_text(380, 485, font_size=25, text=str(points_scored), color="red")


def reset_score(top_y, current_score, num_turn):
    """Checks if the bottom wall has been hit and resets score points earned to zero."""
    if top_y + BALL_RADIUS * 2 >= CANVAS_HEIGHT and num_turn != 1:
        current_score = 0

    return current_score


def update_points_scored(points_scored, brick_points):
    """Takes points allocated to a brick and calculates points earned."""
    points_scored += brick_points
    print("points scored", points_scored)

    return points_scored


def get_brick_points(colliders, brick_points, red_bricks, orange_bricks, yellow_bricks, green_bricks, cyan_bricks):
    """Allocates points to each brick based on color."""
    
    if colliders in red_bricks:
        brick_points = 9
        print("red brick hit: ", brick_points, "points")
    elif colliders in orange_bricks:
        brick_points = 7
        print("orange brick hit: ", brick_points,  "points")
    elif colliders in yellow_bricks:
        brick_points = 5
        print("yellow brick hit: ", brick_points, "points")
    elif colliders in green_bricks:
        brick_points = 3
        print("green brick hit: ", brick_points, "points")
    elif colliders in cyan_bricks:
        brick_points = 1
        print("cyan brick hit: ", brick_points, "point")

    return brick_points


def calculate_num_bricks(num_bricks):
    num_bricks -= 1

    return num_bricks


def my_func(canvas, ball, left_x, top_y, change_x, change_y):
    """Adjusts x or y coordinates to bounce the ball off the walls."""
    if left_x < 0 or left_x + BALL_RADIUS * 2 >= CANVAS_WIDTH:
        change_x = -change_x
    if top_y < 0:
        change_y = -change_y
    if top_y + BALL_RADIUS * 2 >= CANVAS_HEIGHT:
        reset_ball_to_center(canvas, ball)
        change_y = +change_y

    return change_x, change_y


def reset_ball_to_center(canvas, ball):
    """Moves the ball to it's initial position on the canvas."""
    left_x = CANVAS_WIDTH / 2
    top_y = CANVAS_HEIGHT / 2
    canvas.moveto(ball, left_x, top_y)


def update_num_turn(top_y, num_turn):
    """Updates the number of rounds played."""
    if top_y + BALL_RADIUS * 2 >= CANVAS_HEIGHT:
        num_turn -= 1

        print("turn ", num_turn)
    return num_turn


def get_colliding_object(canvas, ball):
    """Identifies the overlapping object and returns it."""
    upper_coordinates = get_bounding_box_upper_coordinates(canvas, ball)
    x_1 = upper_coordinates[0]
    y_1 = upper_coordinates[1]
    bottom_coordinates = get_bounding_box_bottom_coordinates(canvas, ball)
    x_2 = bottom_coordinates[0]
    y_2 = bottom_coordinates[1]
    colliders = canvas.find_overlapping(x_1, y_1, x_2, y_2)
    if len(colliders) > 1:
        if colliders[0] == ball:
            return colliders[1]
        else:
            return colliders[0]


def get_colliding_list(canvas, ball):
    """Checks if there are any overlapping objects and returns them."""
    upper_coordinates = get_bounding_box_upper_coordinates(canvas, ball)
    x_1 = upper_coordinates[0]
    y_1 = upper_coordinates[1]
    bottom_coordinates = get_bounding_box_bottom_coordinates(canvas, ball)
    x_2 = x_1 + bottom_coordinates[0]
    y_2 = y_1 + bottom_coordinates[1]
    colliding_list = canvas.find_overlapping(x_1, y_1, x_2, y_2)
    if len(colliding_list) > 1:
        return colliding_list

    return None


def get_bounding_box_upper_coordinates(canvas, ball):
    """Calculates upper-left corner coordinates of the bounding box and returns them as a tuple."""
    left_x = canvas.coords(ball)[0]
    top_y = canvas.coords(ball)[1]

    #print("left x top y: " + left_x, top_y)
    return left_x, top_y


def get_bounding_box_bottom_coordinates(canvas, ball):
    """Calculates bottom-right corner coordinates of the bounding box and returns then as a tuple. """
    upper_coordinates = get_bounding_box_upper_coordinates(canvas, ball)
    left_x = upper_coordinates[0]
    top_y = upper_coordinates[1]
    right_x = left_x + BALL_RADIUS * 2
    bottom_y = top_y + BALL_RADIUS * 2
    #print("right x bottom y: " + right_x, bottom_y)

    return right_x, bottom_y


def create_paddle(canvas):
    left_x = CANVAS_WIDTH // 2
    top_y = CANVAS_HEIGHT - PADDLE_Y
    right_x = left_x + PADDLE_WIDTH
    bottom_y = top_y + PADDLE_HEIGHT

    return canvas.create_rectangle(left_x, top_y, right_x, bottom_y)


def create_ball(canvas):
    left_x = CANVAS_WIDTH // 2
    top_y = CANVAS_HEIGHT // 2
    right_x = left_x + BALL_RADIUS * 2
    bottom_y = top_y + BALL_RADIUS * 2

    return canvas.create_oval(left_x, top_y, right_x, bottom_y, "blue")


def create_bricks(canvas):
    """Creates a grid of bricks and returns it."""
    bricks = []
    for row in range(N_BRICKS):
        for col in range(N_BRICKS):
            left_x = (col * BRICK_GAP) + (col * BRICK_WIDTH)
            top_y = 60 + (row * BRICK_GAP) + (row * BRICK_HEIGHT)
            right_x = left_x + BRICK_WIDTH
            bottom_y = top_y + BRICK_HEIGHT
            brick_color = get_brick_color(row)
            bricks.append(canvas.create_rectangle(left_x, top_y, right_x, bottom_y, color = brick_color))

    #print("bricks: ",bricks)
    return bricks


def get_brick_color(row):
    """Takes a row number to determine what the brick color should be."""
    if row == 0 or row == 1:
        return  "red"
    elif row == 2 or row == 3:
        return  "orange"
    elif row == 4 or row == 5:
        return  "yellow"
    elif row == 6 or row == 7:
        return  "green"
    elif row == 8 or row == 9:
        return  "cyan"


if __name__ == '__main__':
    main()
