import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

user = Player()
car_manager = CarManager()
score = Scoreboard()

screen.listen()
screen.onkey(user.up,"w")
screen.onkey(user.down, "s")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()

    car_manager.create_car()
    car_manager.move_cars()

    for car in car_manager.all_cars:
        if car.distance(user) < 25:
            game_is_on = False
            score.game_over()

    if user.is_at_finish_line():
        user.go_to_start()
        car_manager.level_up()
        score.next_level()

screen.exitonclick()