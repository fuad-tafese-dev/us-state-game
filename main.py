import turtle
import pandas as pd
screen = turtle.Screen()
screen.title("U.S. State Game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)
tim = turtle.Turtle()
tim.penup()
tim.hideturtle()
score = 0
data = pd.read_csv("./50_states.csv")
states_list = data['state'].to_list()
df = pd.DataFrame(states_list)
df.to_csv('state_to_learn.csv')
guessed_state = []

while score < 50:
    user_answer = screen.textinput(title=f"{score}/50 States Correct", prompt="Guess a state's name?").title()
    if user_answer in states_list and user_answer not in guessed_state:
        # guessed_state.append(user_answer)
        state_name = data[data.state == user_answer]
        state_x_cor = int(state_name.x)
        state_y_cor = int(state_name.y)
        tim.goto(state_x_cor, state_y_cor)
        tim.write(arg=user_answer, align="center")
        score += 1
screen.mainloop()
# def get_mouse_click_co_or():

    # while score < 50:
    #     user_answer = screen.textinput(title=f"{score}/50 States Correct", prompt="Guess a state's name?").title()
    #     if user_answer in states_list:
    #
    #         score += 1
    #
    #
    #

    # print(x, y)


# screen.onscreenclick(get_mouse_click_co_or)



