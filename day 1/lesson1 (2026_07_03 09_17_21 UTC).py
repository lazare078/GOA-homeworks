from turtle import *


#we want to paint a house

#step 1: draw a square
width(7)
color("purple")
forward(200)
left(90)

forward(200)
left(90)

forward(200)
left(90)

forward(200)
left(90)
#end of square

#drawing a door
begin_fill
forward(70)
color("yellow")
left(90)
forward(120)  #height of the door
right(90)
forward(60)
right(90)
forward(120)

penup()
goto(200, 200)
pendown()


color("red") #roof
begin_fill()
right(150)
forward(200)
left(120)
forward(200)
end_fill()

#windows
#window N1
penup()
goto(25, 130)
left(85)
pendown()

color("blue")
begin_fill()
forward(30)
left(90)
forward(30)
left(90)
forward(30)
left(90)
forward(30)
left(90)
end_fill()



#window N2 

penup()
goto(140, 130)
left(90)
pendown()

color("blue")
begin_fill()
forward(30)
left(90)
forward(30)
left(90)
forward(30)
left(90)
forward(30)
left(90)
end_fill()

exitonclick()