import pandas as pd
import turtle

image = "blank_states_img.gif"
screen = turtle.Screen()
screen.addshape(image)
turtle.shape(image)

write_turtle = turtle.Turtle()
write_turtle.hideturtle()
write_turtle.penup()

df = pd.DataFrame(pd.read_csv("50_states.csv"))
df.state = df.state.str.title()
df["found"] = "Unfound"
print(df)

guess_right = 0
guess_prompt = "What is your guess?"
game_on = True
while guess_right < 2:
    answer_state = screen.textinput(f"{guess_right}/50 States Correct", guess_prompt)
    answer_state = answer_state.title()
    if answer_state == "Exit":
        break
    else:
        df_state = df[(df["state"] == answer_state) & (df["found"] == "Unfound")]
        if len(df_state) != 0:
            guess_right += 1
            df.loc[df.state == answer_state, "found"] = "Found"
            x = df_state.x.item()
            y = df_state.y.item()
            write_turtle.goto(x,y)
            write_turtle.write(f"{answer_state}", align='center', font=("Arial", 10, "bold"))

df.to_csv("50_states_results.csv")
screen.exitonclick()
