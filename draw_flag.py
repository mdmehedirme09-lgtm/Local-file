from graphics import Canvas
import random

CANVAS_WIDTH = 450
CANVAS_HEIGHT = 300

def main():
    canvas = Canvas(CANVAS_WIDTH, CANVAS_HEIGHT)
    # TODO, your code here
    canvas.create_rectangle(0,0,CANVAS_WIDTH,CANVAS_HEIGHT//2,'red')
    # keep the window open until the user clicks inside it
    canvas.wait_for_click()
    

if __name__ == '__main__':
    main()