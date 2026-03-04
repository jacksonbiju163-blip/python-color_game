from breezypythongui import EasyFrame
import random

class ColorGame(EasyFrame):

    def __init__(self):
        EasyFrame.__init__(self, title="Color Sensy Game")

        self.colors = ['Red','Blue','Green','Pink','Black','Yellow','Orange','White','Purple','Brown']
        self.score = 0
        self.timeleft = 30
        self.current_color = ""

        self.addLabel(text="Type the COLOR of the word (not the word)", row=0, column=0, columnspan=2)

        self.scoreLabel = self.addLabel(text="Score: 0", row=1, column=0)
        self.timeLabel = self.addLabel(text="Time left: 30", row=1, column=1)

        self.wordLabel = self.addLabel(text="", row=2, column=0, columnspan=2)

        self.entry = self.addTextField("", row=3, column=0, columnspan=2)

        self.addButton(text="Start Game", row=4, column=0, command=self.startGame)
        self.addButton(text="Submit", row=4, column=1, command=self.checkAnswer)

    def startGame(self):
        self.score = 0
        self.timeleft = 30
        self.scoreLabel["text"] = "Score: 0"
        self.nextColor()
        self.countdown()

    def nextColor(self):
        word = random.choice(self.colors)
        self.current_color = random.choice(self.colors)

        self.wordLabel["text"] = word
        self.wordLabel["foreground"] = self.current_color

    def checkAnswer(self):
        if self.timeleft > 0:
            answer = self.entry.getText()

            if answer.lower() == self.current_color.lower():
                self.score += 1

            self.scoreLabel["text"] = "Score: " + str(self.score)
            self.entry.setText("")
            self.nextColor()

    def countdown(self):
        if self.timeleft > 0:
            self.timeleft -= 1
            self.timeLabel["text"] = "Time left: " + str(self.timeleft)
            self.after(1000, self.countdown)
        else:
            self.wordLabel["text"] = "Game Over"

def main():
    ColorGame().mainloop()

if __name__ == "__main__":
    main()