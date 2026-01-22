import tkinter as tk
import random
from tkinter import messagebox
from PIL import Image, ImageTk
from tkinter import Label




class MemoryMatchGame:
    def __init__(self, master):
        self.master = master
        self.bg_image = Image.open(r"C:\Users\kittu\OneDrive\Desktop\SHALEM\BG1.JPG")
        self.bg_image = self.bg_image.resize((1700, 1000), Image.LANCZOS)
        self.bg = ImageTk.PhotoImage(self.bg_image)
        
        self.background_label = tk.Label(master, image=self.bg)
        self.background_label.place(x=0, y=0, relwidth=1, relheight=1)

        self.master.title("Memory Match Game")
        self.master.geometry("800x600")
        self.card_images = ['🍎', '🍌', '🍒', '🍇', '🍉', '🍍', '🍓', '🥝', '🍑', '🍊', '🍋', '🍈'] * 2
        self.card_images = random.sample(self.card_images, len(self.card_images))
        self.cards = []
        self.first_card = None
        self.second_card = None
        self.first_card_index = None
        self.second_card_index = None
        self.matched_cards = 0

        self.create_widgets()

    def create_widgets(self):
        self.frame = tk.Frame(self.master, bg="white")  # Optional: set a background color for the frame
        self.frame.pack(side=tk.RIGHT, padx=10, pady=10)  # Pack frame to the right

        for i in range(6):  # 6 rows
            row = []
            for j in range(4):  # 4 columns
                card = tk.Button(self.frame, text="❓", width=4, height=2,
                                 command=lambda i=i, j=j: self.flip_card(i, j), bg=self.get_random_color(), font=("Arial", 20))
                card.grid(row=i, column=j, padx=5, pady=5)
                row.append(card)
            self.cards.append(row)

        self.start_button = tk.Button(self.frame, text="Start Game", font=("Arial Black", 16), command=self.start_game)
        self.start_button.grid(row=6, column=0, columnspan=4, pady=10)  # Place start button in the frame

    def get_random_color(self):
        colors = ["#FFB3BA",  "#FFDFBA",  "#FFFFBA",  "#BAFFC9",  "#BAE1FF",  "#FFBAF1"  ]
        return random.choice(colors)

    def show_cards(self):
        for i in range(6):
            for j in range(4):
                self.cards[i][j].config(text=self.card_images[i * 4 + j], state=tk.DISABLED)

    def start_game(self):
        self.matched_cards = 0  # Reset matched cards
        self.show_cards()  # Show all cards for 5 seconds
        self.master.after(5000, self.hide_cards)  # Hide cards after 5 seconds

    def hide_cards(self):
        for i in range(6):
            for j in range(4):
                self.cards[i][j].config(text="❓", state=tk.NORMAL)  # Show question marks again

    def flip_card(self, i, j):
        if self.first_card is None:
            self.first_card = self.cards[i][j]
            self.first_card_index = (i, j)
            self.first_card.config(text=self.card_images[i * 4 + j], state=tk.DISABLED)
        elif self.second_card is None:
            self.second_card = self.cards[i][j]
            self.second_card_index = (i, j)
            self.second_card.config(text=self.card_images[i * 4 + j], state=tk.DISABLED)

            self.master.after(1000, self.check_for_match)

    def check_for_match(self):
        if self.first_card and self.second_card:
            if self.card_images[self.first_card_index[0] * 4 + self.first_card_index[1]] == \
               self.card_images[self.second_card_index[0] * 4 + self.second_card_index[1]]:
                self.matched_cards += 2
                if self.matched_cards == 24:  # Adjusted for 24 cards
                    self.end_game()
            else:
                self.first_card.config(text="❓", state=tk.NORMAL)
                self.second_card.config(text="❓", state=tk.NORMAL)

            self.first_card = None
            self.second_card = None

    def end_game(self):
        messagebox.showinfo("Congratulations!", "You finished the game!")
        self.master.destroy()  # Close the game after completion

class NumberGuessingGame:
    def __init__(self, master):
        self.bg_image = Image.open(r"C:\Users\kittu\OneDrive\Desktop\SHALEM\bg222.jpg")
        self.bg_image = self.bg_image.resize((1600, 1000), Image.LANCZOS)  # Resize if necessary
        self.bg = ImageTk.PhotoImage(self.bg_image)
        self.background_label = Label(master, image=self.bg)
        self.background_label.place(x=0, y=0, relwidth=1, relheight=1)

        self.master = master
        self.master.title("Number Guessing Game")
        self.master.geometry("400x300")
        self.master.config(bg="#f0f8ff")  # Light blue background

        self.target_number = random.randint(1, 100)
        self.attempts = 0

        self.label = tk.Label(self.master, text="Guess a number between 1 and 100:", font=("Arial Black", 14), bg="#f0f8ff")
        self.label.pack(pady=20)

        self.entry = tk.Entry(self.master, font=("Arial", 14), bg="#ffffff")
        self.entry.pack(pady=10)

        self.submit_button = tk.Button(self.master, text="Submit Guess", command=self.check_guess, font=("Arial Black", 14), bg="#4caf50", fg="white")
        self.submit_button.pack(pady=10)

        self.restart_button = tk.Button(self.master, text="Restart Game", command=self.restart_game, font=("Arial Black", 14), bg="#f44336", fg="white")
        self.restart_button.pack(pady=10)

    def check_guess(self):
        try:
            guess = int(self.entry.get())
            self.attempts += 1
            if guess < self.target_number:
                messagebox.showinfo("Hint", "Too low! Try again.")
            elif guess > self.target_number:
                messagebox.showinfo("Hint", "Too high! Try again.")
            else:
                messagebox.showinfo("Congratulations!", f"You guessed it in {self.attempts} attempts!")
                self.restart_game()
        except ValueError:
            messagebox.showwarning("Invalid Input", "Please enter a valid number.")

    def restart_game(self):
        self.target_number = random.randint(1, 100)
        self.attempts = 0
        self.entry.delete(0, tk.END)


class TicTacToe:
    def __init__(self, master):
        self.bg_image = Image.open(r"C:\Users\kittu\OneDrive\Desktop\SHALEM\bg3.jpg")
        self.bg_image = self.bg_image.resize((1600, 1000), Image.LANCZOS)  # Resize if necessary
        self.bg = ImageTk.PhotoImage(self.bg_image)
        self.background_label = tk.Label(master, image=self.bg)
        self.background_label.place(x=0, y=0, relwidth=1, relheight=1)

        self.master = master
        self.master.title("Tic Tac Toe")
        self.master.geometry("600x700")  # Increased size for better layout
        self.master.config(bg="#e0f7fa")  # Light cyan background

        self.board = [None] * 9
        self.current_player = "X"

        self.frame = tk.Frame(self.master)  # Create a frame for centering
        self.frame.place(relx=0.5, rely=0.5, anchor='center')  # Center the frame

        self.buttons = []
        for i in range(3):
            row = []
            for j in range(3):
                button = tk.Button(self.frame, text="", font=("Arial Black", 30), width=5, height=2,
                                   command=lambda i=i, j=j: self.make_move(i, j), bg="#fff59d")
                button.grid(row=i, column=j, padx=10, pady=10)  # Increased padding for better spacing
                row.append(button)
            self.buttons.append(row)

        self.restart_button = tk.Button(self.master, text="Restart Game", command=self.restart_game, font=("Arial Black", 16), bg="#ff4081", fg="white")
        self.restart_button.pack(pady=20)  # Use pack for the restart button for easier positioning

    def make_move(self, i, j):
        if not self.board[i * 3 + j] and not self.check_winner():
            self.board[i * 3 + j] = self.current_player
            self.buttons[i][j].config(text=self.current_player, bg="#b2dfdb")
            if self.check_winner():
                messagebox.showinfo("Game Over", f"{self.current_player} wins!")
            elif all(self.board):
                messagebox.showinfo("Game Over", "It's a tie!")
            else:
                self.current_player = "O" if self.current_player == "X" else "X"

    def check_winner(self):
        winning_combinations = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),  # horizontal
            (0, 3, 6), (1, 4, 7), (2, 5, 8),  # vertical
            (0, 4, 8), (2, 4, 6)               # diagonal
        ]
        for combo in winning_combinations:
            if self.board[combo[0]] == self.board[combo[1]] == self.board[combo[2]] != None:
                return True
        return False

    def restart_game(self):
        self.board = [None] * 9
        self.current_player = "X"
        for row in self.buttons:
            for button in row:
                button.config(text="", bg="#fff59d")
class RockPaperScissors:
    def __init__(self, master):
        self.bg_image = Image.open(r"C:\Users\kittu\OneDrive\Desktop\SHALEM\bg44.jpg")
        self.bg_image = self.bg_image.resize((1600, 1000), Image.LANCZOS)  # Resize if necessary
        self.bg = ImageTk.PhotoImage(self.bg_image)
        self.background_label = Label(master, image=self.bg)
        self.background_label.place(x=0, y=0, relwidth=1, relheight=1)

        self.master = master
        self.master.title("Rock, Paper, Scissors")
        self.master.geometry("400x300")
        self.master.config(bg="#e3f2fd")  # Light blue background

        self.label = tk.Label(self.master, text="Choose your move:", font=("Arial Black", 16), bg="#e3f2fd")
        self.label.pack(pady=20)

        self.choices = ["Rock", "Paper", "Scissors"]
        for choice in self.choices:
            button = tk.Button(self.master, text=choice, command=lambda c=choice: self.play(c),
                               font=("Arial Black", 14), bg="#4caf50", fg="white", width=10)
            button.pack(pady=10)

        self.restart_button = tk.Button(self.master, text="Restart Game", command=self.restart_game, font=("Arial Black", 14), bg="#ff4081", fg="white")
        self.restart_button.pack(pady=10)

    def play(self, user_choice):
        computer_choice = random.choice(self.choices)
        result = self.determine_winner(user_choice, computer_choice)
        messagebox.showinfo("Result", f"You chose: {user_choice}\nComputer chose: {computer_choice}\nResult: {result}")

    def determine_winner(self, user, computer):
        if user == computer:
            return "It's a tie!"
        elif (user == "Rock" and computer == "Scissors") or \
             (user == "Paper" and computer == "Rock") or \
             (user == "Scissors" and computer == "Paper"):
            return "You win!"
        else:
            return "You lose!"

    def restart_game(self):
        messagebox.showinfo("Game Restarted", "You can play again!")


class FlashcardQuiz:
    def __init__(self, master):
        self.bg_image = Image.open(r"C:\Users\kittu\OneDrive\Desktop\SHALEM\bg555.jpg")
        self.bg_image = self.bg_image.resize((1600, 1000), Image.LANCZOS)  # Resize if necessary
        self.bg = ImageTk.PhotoImage(self.bg_image)
        self.background_label = Label(master, image=self.bg)
        self.background_label.place(x=0, y=0, relwidth=1, relheight=1)

        self.master = master
        self.master.title("Flashcard Quiz")
        self.master.geometry("400x300")
        self.master.config(bg="#ffe0b2")  # Light orange background

        self.flashcards = {
            "What is the capital of France?": "Paris",
            "What is 2 + 2?": "4",
            "What is the largest planet in our solar system?": "Jupiter",
            "Who wrote 'Romeo and Juliet'?": "Shakespeare",
            "What is the boiling point of water?": "100°C",
        }
        self.questions = list(self.flashcards.keys())
        self.current_question = None

        self.label = tk.Label(self.master, text="", font=("Arial Black", 16), bg="#ffe0b2")
        self.label.pack(pady=20)

        self.entry = tk.Entry(self.master, font=("Arial Black", 14), bg="#ffffff")
        self.entry.pack(pady=10)

        self.submit_button = tk.Button(self.master, text="Submit Answer", command=self.check_answer, font=("Arial", 14), bg="#4caf50", fg="white")
        self.submit_button.pack(pady=10)

        self.restart_button = tk.Button(self.master, text="Next Question", command=self.next_question, font=("Arial", 14), bg="#ff4081", fg="white")
        self.restart_button.pack(pady=10)

        self.next_question()  # Load the first question

    def next_question(self):
        self.current_question = random.choice(self.questions)
        self.label.config(text=self.current_question)
        self.entry.delete(0, tk.END)

    def check_answer(self):
        answer = self.entry.get()
        if answer.lower() == self.flashcards[self.current_question].lower():
            messagebox.showinfo("Correct!", "You got it right!")
        else:
            messagebox.showinfo("Incorrect", f"The correct answer is: {self.flashcards[self.current_question]}")
        self.next_question()  # Load the next question



        self.restart_button = tk.Button(self.master, text="Restart Game", command=self.restart_game, font=("Arial Black", 14))
        self.restart_button.pack(pady=10)

        self.update_display()

    
class SimonSays:
    def __init__(self, master):
        self.bg_image = Image.open(r"C:\Users\kittu\OneDrive\Desktop\SHALEM\bg6.webp")
        self.bg_image = self.bg_image.resize((1600,800), Image.LANCZOS)  # Resize if necessary
        self.bg = ImageTk.PhotoImage(self.bg_image)
        self.background_label = Label(master, image=self.bg)
        self.background_label.place(x=0, y=0, relwidth=1, relheight=1)

        self.master = master
        self.master.title("Simon Says")
        self.master.geometry("400x400")
        self.sequence = []
        self.user_sequence = []
        self.level = 0

        self.colors = ["red", "green", "blue", "yellow"]
        self.color_buttons = {
            "red": tk.Button(self.master, bg="red", command=lambda: self.user_input("red"), height=5, width=10),
            "green": tk.Button(self.master, bg="green", command=lambda: self.user_input("green"), height=5, width=10),
            "blue": tk.Button(self.master, bg="blue", command=lambda: self.user_input("blue"), height=5, width=10),
            "yellow": tk.Button(self.master, bg="yellow", command=lambda: self.user_input("yellow"), height=5, width=10),
        }

        for button in self.color_buttons.values():
            button.pack(side=tk.TOP, padx=10, pady=5)

        self.label = tk.Label(self.master, text="Press 'Start' to begin!", font=("Arial Black", 16))
        self.label.pack(pady=20)

        self.start_button = tk.Button(self.master, text="Start Game", command=self.start_game, font=("Arial Black", 14))
        self.start_button.pack(pady=10)

    def start_game(self):
        self.level = 0
        self.sequence = []
        self.next_round()

    def next_round(self):
        self.level += 1
        self.user_sequence = []
        self.sequence.append(random.choice(self.colors))  # Add a new color to the sequence
        self.show_sequence()

    def show_sequence(self):
        for index, color in enumerate(self.sequence):
            self.master.after(index * 1000, self.highlight_color, color)

    def highlight_color(self, color):
        # Highlight the button by changing its background temporarily
        original_color = self.color_buttons[color]["bg"]
        self.color_buttons[color].config(bg="white")
        self.master.after(500, lambda: self.color_buttons[color].config(bg=original_color))

        if color == self.sequence[-1]:
            # After showing the sequence, enable user input
            self.label.config(text="Your turn!")

    def user_input(self, color):
        # Append the user's color choice to their sequence
        self.user_sequence.append(color)

        # Check if the user_sequence is empty (this prevents IndexError)
        if not self.sequence or len(self.user_sequence) == 0:
            return

        # Check the last user input against the corresponding item in the sequence
        if color != self.sequence[len(self.user_sequence) - 1]:
            messagebox.showinfo("Game Over", "Wrong color! Try again.")
            self.start_game()  # Restart the game
            return

        # If the user has inputted all colors in the current sequence
        if len(self.user_sequence) == len(self.sequence):
            messagebox.showinfo("Correct!", "Good job! Next round.")
            self.next_round()



class MainMenu:
    def __init__(self, master):
        self.bg_image = Image.open("C:/Users/kittu/OneDrive/Desktop/SHALEM/bg.jpg")
        self.bg_image = self.bg_image.resize((1600, 1000), Image.LANCZOS)  # Resize if necessary
        self.bg = ImageTk.PhotoImage(self.bg_image)

        # Optionally, use a Label to display the background image
        self.background_label = Label(master, image=self.bg)
        self.background_label.place(x=0, y=0, relwidth=1, relheight=1)

        self.master = master
        self.master.title("Game Menu")
        self.master.geometry("400x400")

        self.label = tk.Label(self.master, text="CHOOSE A GAME TO PLAY:", font=("Arial Black", 20), fg="White", bg="#B89A6A")
        self.label.pack(pady=20)

        self.memory_button = tk.Button(self.master, text="Memory Match", command=self.start_memory_match, font=("Arial Black", 16), bg="#8e24aa", fg="White")
        self.memory_button.pack(pady=10)

        self.number_button = tk.Button(self.master, text="Number Guessing", command=self.start_number_guessing, font=("Arial Black", 16), bg="#8e24aa", fg="white")
        self.number_button.pack(pady=10)

        self.tic_tac_toe_button = tk.Button(self.master, text="Tic Tac Toe", command=self.start_tic_tac_toe, font=("Arial Black", 16), bg="#8e24aa", fg="white")
        self.tic_tac_toe_button.pack(pady=10)

        self.rock_paper_scissors_button = tk.Button(self.master, text="Rock Paper Scissors", command=self.start_rock_paper_scissors, font=("Arial Black", 16), bg="#8e24aa", fg="white")
        self.rock_paper_scissors_button.pack(pady=10)

        self.flashcard_quiz_button = tk.Button(self.master, text="Flashcard Quiz", command=self.start_flashcard_quiz, font=("Arial Black", 16), bg="#8e24aa", fg="white")
        self.flashcard_quiz_button.pack(pady=10)


        self.simon_says_button = tk.Button(self.master, text="Simon Says", command=self.start_simon_says_game, font=("Arial Black", 16), bg="#8e24aa", fg="white")
        self.simon_says_button.pack(pady=10)

    def start_memory_match(self):
        self.master.destroy()
        memory_match_window = tk.Tk()
        MemoryMatchGame(memory_match_window)
        memory_match_window.mainloop()

    def start_number_guessing(self):
        self.master.destroy()
        number_guessing_window = tk.Tk()
        NumberGuessingGame(number_guessing_window)
        number_guessing_window.mainloop()

    def start_tic_tac_toe(self):
        self.master.destroy()
        tic_tac_toe_window = tk.Tk()
        TicTacToe(tic_tac_toe_window)
        tic_tac_toe_window.mainloop()

    def start_rock_paper_scissors(self):
        self.master.destroy()
        rock_paper_scissors_window = tk.Tk()
        RockPaperScissors(rock_paper_scissors_window)
        rock_paper_scissors_window.mainloop()

    def start_flashcard_quiz(self):
        self.master.destroy()
        flashcard_quiz_window = tk.Tk()
        FlashcardQuiz(flashcard_quiz_window)
        flashcard_quiz_window.mainloop()

    def start_simon_says_game(self):
         self.master.destroy()
         new_window = tk.Tk()
         SimonSays(new_window)
         new_window.mainloop()

if __name__ == "__main__":
    root = tk.Tk()
    menu = MainMenu(root)
    root.mainloop()



import tkinter as tk
import random
from tkinter import messagebox
from PIL import Image, ImageTk
from tkinter import Label




class MemoryMatchGame:
    def __init__(self, master):
        self.master = master
        self.bg_image = Image.open(r"C:\Users\kittu\OneDrive\Desktop\SHALEM\BG1.JPG")
        self.bg_image = self.bg_image.resize((1700, 1000), Image.LANCZOS)
        self.bg = ImageTk.PhotoImage(self.bg_image)
        
        self.background_label = tk.Label(master, image=self.bg)
        self.background_label.place(x=0, y=0, relwidth=1, relheight=1)

        self.master.title("Memory Match Game")
        self.master.geometry("800x600")
        self.card_images = ['🍎', '🍌', '🍒', '🍇', '🍉', '🍍', '🍓', '🥝', '🍑', '🍊', '🍋', '🍈'] * 2
        self.card_images = random.sample(self.card_images, len(self.card_images))
        self.cards = []
        self.first_card = None
        self.second_card = None
        self.first_card_index = None
        self.second_card_index = None
        self.matched_cards = 0

        self.create_widgets()

    def create_widgets(self):
        self.frame = tk.Frame(self.master, bg="white")  # Optional: set a background color for the frame
        self.frame.pack(side=tk.RIGHT, padx=10, pady=10)  # Pack frame to the right

        for i in range(6):  # 6 rows
            row = []
            for j in range(4):  # 4 columns
                card = tk.Button(self.frame, text="❓", width=4, height=2,
                                 command=lambda i=i, j=j: self.flip_card(i, j), bg=self.get_random_color(), font=("Arial", 20))
                card.grid(row=i, column=j, padx=5, pady=5)
                row.append(card)
            self.cards.append(row)

        self.start_button = tk.Button(self.frame, text="Start Game", font=("Arial Black", 16), command=self.start_game)
        self.start_button.grid(row=6, column=0, columnspan=4, pady=10)  # Place start button in the frame

    def get_random_color(self):
        colors = ["#FFB3BA",  "#FFDFBA",  "#FFFFBA",  "#BAFFC9",  "#BAE1FF",  "#FFBAF1"  ]
        return random.choice(colors)

    def show_cards(self):
        for i in range(6):
            for j in range(4):
                self.cards[i][j].config(text=self.card_images[i * 4 + j], state=tk.DISABLED)

    def start_game(self):
        self.matched_cards = 0  # Reset matched cards
        self.show_cards()  # Show all cards for 5 seconds
        self.master.after(5000, self.hide_cards)  # Hide cards after 5 seconds

    def hide_cards(self):
        for i in range(6):
            for j in range(4):
                self.cards[i][j].config(text="❓", state=tk.NORMAL)  # Show question marks again

    def flip_card(self, i, j):
        if self.first_card is None:
            self.first_card = self.cards[i][j]
            self.first_card_index = (i, j)
            self.first_card.config(text=self.card_images[i * 4 + j], state=tk.DISABLED)
        elif self.second_card is None:
            self.second_card = self.cards[i][j]
            self.second_card_index = (i, j)
            self.second_card.config(text=self.card_images[i * 4 + j], state=tk.DISABLED)

            self.master.after(1000, self.check_for_match)

    def check_for_match(self):
        if self.first_card and self.second_card:
            if self.card_images[self.first_card_index[0] * 4 + self.first_card_index[1]] == \
               self.card_images[self.second_card_index[0] * 4 + self.second_card_index[1]]:
                self.matched_cards += 2
                if self.matched_cards == 24:  # Adjusted for 24 cards
                    self.end_game()
            else:
                self.first_card.config(text="❓", state=tk.NORMAL)
                self.second_card.config(text="❓", state=tk.NORMAL)

            self.first_card = None
            self.second_card = None

    def end_game(self):
        messagebox.showinfo("Congratulations!", "You finished the game!")
        self.master.destroy()  # Close the game after completion

class NumberGuessingGame:
    def __init__(self, master):
        self.bg_image = Image.open(r"C:\Users\kittu\OneDrive\Desktop\SHALEM\bg222.jpg")
        self.bg_image = self.bg_image.resize((1600, 1000), Image.LANCZOS)  # Resize if necessary
        self.bg = ImageTk.PhotoImage(self.bg_image)
        self.background_label = Label(master, image=self.bg)
        self.background_label.place(x=0, y=0, relwidth=1, relheight=1)

        self.master = master
        self.master.title("Number Guessing Game")
        self.master.geometry("400x300")
        self.master.config(bg="#f0f8ff")  # Light blue background

        self.target_number = random.randint(1, 100)
        self.attempts = 0

        self.label = tk.Label(self.master, text="Guess a number between 1 and 100:", font=("Arial Black", 14), bg="#f0f8ff")
        self.label.pack(pady=20)

        self.entry = tk.Entry(self.master, font=("Arial", 14), bg="#ffffff")
        self.entry.pack(pady=10)

        self.submit_button = tk.Button(self.master, text="Submit Guess", command=self.check_guess, font=("Arial Black", 14), bg="#4caf50", fg="white")
        self.submit_button.pack(pady=10)

        self.restart_button = tk.Button(self.master, text="Restart Game", command=self.restart_game, font=("Arial Black", 14), bg="#f44336", fg="white")
        self.restart_button.pack(pady=10)

    def check_guess(self):
        try:
            guess = int(self.entry.get())
            self.attempts += 1
            if guess < self.target_number:
                messagebox.showinfo("Hint", "Too low! Try again.")
            elif guess > self.target_number:
                messagebox.showinfo("Hint", "Too high! Try again.")
            else:
                messagebox.showinfo("Congratulations!", f"You guessed it in {self.attempts} attempts!")
                self.restart_game()
        except ValueError:
            messagebox.showwarning("Invalid Input", "Please enter a valid number.")

    def restart_game(self):
        self.target_number = random.randint(1, 100)
        self.attempts = 0
        self.entry.delete(0, tk.END)


class TicTacToe:
    def __init__(self, master):
        self.bg_image = Image.open(r"C:\Users\kittu\OneDrive\Desktop\SHALEM\bg3.jpg")
        self.bg_image = self.bg_image.resize((1600, 1000), Image.LANCZOS)  # Resize if necessary
        self.bg = ImageTk.PhotoImage(self.bg_image)
        self.background_label = tk.Label(master, image=self.bg)
        self.background_label.place(x=0, y=0, relwidth=1, relheight=1)

        self.master = master
        self.master.title("Tic Tac Toe")
        self.master.geometry("600x700")  # Increased size for better layout
        self.master.config(bg="#e0f7fa")  # Light cyan background

        self.board = [None] * 9
        self.current_player = "X"

        self.frame = tk.Frame(self.master)  # Create a frame for centering
        self.frame.place(relx=0.5, rely=0.5, anchor='center')  # Center the frame

        self.buttons = []
        for i in range(3):
            row = []
            for j in range(3):
                button = tk.Button(self.frame, text="", font=("Arial Black", 30), width=5, height=2,
                                   command=lambda i=i, j=j: self.make_move(i, j), bg="#fff59d")
                button.grid(row=i, column=j, padx=10, pady=10)  # Increased padding for better spacing
                row.append(button)
            self.buttons.append(row)

        self.restart_button = tk.Button(self.master, text="Restart Game", command=self.restart_game, font=("Arial Black", 16), bg="#ff4081", fg="white")
        self.restart_button.pack(pady=20)  # Use pack for the restart button for easier positioning

    def make_move(self, i, j):
        if not self.board[i * 3 + j] and not self.check_winner():
            self.board[i * 3 + j] = self.current_player
            self.buttons[i][j].config(text=self.current_player, bg="#b2dfdb")
            if self.check_winner():
                messagebox.showinfo("Game Over", f"{self.current_player} wins!")
            elif all(self.board):
                messagebox.showinfo("Game Over", "It's a tie!")
            else:
                self.current_player = "O" if self.current_player == "X" else "X"

    def check_winner(self):
        winning_combinations = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),  # horizontal
            (0, 3, 6), (1, 4, 7), (2, 5, 8),  # vertical
            (0, 4, 8), (2, 4, 6)               # diagonal
        ]
        for combo in winning_combinations:
            if self.board[combo[0]] == self.board[combo[1]] == self.board[combo[2]] != None:
                return True
        return False

    def restart_game(self):
        self.board = [None] * 9
        self.current_player = "X"
        for row in self.buttons:
            for button in row:
                button.config(text="", bg="#fff59d")
class RockPaperScissors:
    def __init__(self, master):
        self.bg_image = Image.open(r"C:\Users\kittu\OneDrive\Desktop\SHALEM\bg44.jpg")
        self.bg_image = self.bg_image.resize((1600, 1000), Image.LANCZOS)  # Resize if necessary
        self.bg = ImageTk.PhotoImage(self.bg_image)
        self.background_label = Label(master, image=self.bg)
        self.background_label.place(x=0, y=0, relwidth=1, relheight=1)

        self.master = master
        self.master.title("Rock, Paper, Scissors")
        self.master.geometry("400x300")
        self.master.config(bg="#e3f2fd")  # Light blue background

        self.label = tk.Label(self.master, text="Choose your move:", font=("Arial Black", 16), bg="#e3f2fd")
        self.label.pack(pady=20)

        self.choices = ["Rock", "Paper", "Scissors"]
        for choice in self.choices:
            button = tk.Button(self.master, text=choice, command=lambda c=choice: self.play(c),
                               font=("Arial Black", 14), bg="#4caf50", fg="white", width=10)
            button.pack(pady=10)

        self.restart_button = tk.Button(self.master, text="Restart Game", command=self.restart_game, font=("Arial Black", 14), bg="#ff4081", fg="white")
        self.restart_button.pack(pady=10)

    def play(self, user_choice):
        computer_choice = random.choice(self.choices)
        result = self.determine_winner(user_choice, computer_choice)
        messagebox.showinfo("Result", f"You chose: {user_choice}\nComputer chose: {computer_choice}\nResult: {result}")

    def determine_winner(self, user, computer):
        if user == computer:
            return "It's a tie!"
        elif (user == "Rock" and computer == "Scissors") or \
             (user == "Paper" and computer == "Rock") or \
             (user == "Scissors" and computer == "Paper"):
            return "You win!"
        else:
            return "You lose!"

    def restart_game(self):
        messagebox.showinfo("Game Restarted", "You can play again!")


class FlashcardQuiz:
    def __init__(self, master):
        self.bg_image = Image.open(r"C:\Users\kittu\OneDrive\Desktop\SHALEM\bg555.jpg")
        self.bg_image = self.bg_image.resize((1600, 1000), Image.LANCZOS)  # Resize if necessary
        self.bg = ImageTk.PhotoImage(self.bg_image)
        self.background_label = Label(master, image=self.bg)
        self.background_label.place(x=0, y=0, relwidth=1, relheight=1)

        self.master = master
        self.master.title("Flashcard Quiz")
        self.master.geometry("400x300")
        self.master.config(bg="#ffe0b2")  # Light orange background

        self.flashcards = {
            "What is the capital of France?": "Paris",
            "What is 2 + 2?": "4",
            "What is the largest planet in our solar system?": "Jupiter",
            "Who wrote 'Romeo and Juliet'?": "Shakespeare",
            "What is the boiling point of water?": "100°C",
            "What is the tallest mountain in the world?": "Mount Everest",
            "Who is known as the Father of Geometry?": "Euclid",
            "What gas do plants absorb from the atmosphere?": "Carbon dioxide",
            "What is the capital city of Australia?": "Canberra",
            "Which element has the atomic number 1?": "Hydrogen",
            "Who discovered penicillin?": "Alexander Fleming",
            "What is the hardest natural substance on Earth?": "Diamond",
            "Which planet is known as the Red Planet?": "Mars",
            "What is the longest river in the world?": "Nile",
            "Who was the first person to walk on the moon?": "Neil Armstrong",
        }
        self.questions = list(self.flashcards.keys())
        self.current_question = None

        self.label = tk.Label(self.master, text="", font=("Arial Black", 16), bg="#ffe0b2")
        self.label.pack(pady=20)

        self.entry = tk.Entry(self.master, font=("Arial Black", 14), bg="#ffffff")
        self.entry.pack(pady=10)

        self.submit_button = tk.Button(self.master, text="Submit Answer", command=self.check_answer, font=("Arial Black", 14), bg="#4caf50", fg="white")
        self.submit_button.pack(pady=10)

        self.restart_button = tk.Button(self.master, text="Next Question", command=self.next_question, font=("Arial Black", 14), bg="#ff4081", fg="white")
        self.restart_button.pack(pady=10)

        self.next_question()  # Load the first question

    def next_question(self):
        self.current_question = random.choice(self.questions)
        self.label.config(text=self.current_question)
        self.entry.delete(0, tk.END)

    def check_answer(self):
        answer = self.entry.get()
        if answer.lower() == self.flashcards[self.current_question].lower():
            messagebox.showinfo("Correct!", "You got it right!")
        else:
            messagebox.showinfo("Incorrect", f"The correct answer is: {self.flashcards[self.current_question]}")
        self.next_question()  # Load the next question



        self.restart_button = tk.Button(self.master, text="Restart Game", command=self.restart_game, font=("Arial Black", 14))
        self.restart_button.pack(pady=10)

        self.update_display()

    
class SimonSays:
    def __init__(self, master):
        self.bg_image = Image.open(r"C:\Users\kittu\OneDrive\Desktop\SHALEM\bg6.webp")
        self.bg_image = self.bg_image.resize((1600,800), Image.LANCZOS)  # Resize if necessary
        self.bg = ImageTk.PhotoImage(self.bg_image)
        self.background_label = Label(master, image=self.bg)
        self.background_label.place(x=0, y=0, relwidth=1, relheight=1)

        self.master = master
        self.master.title("Simon Says")
        self.master.geometry("400x400")
        self.sequence = []
        self.user_sequence = []
        self.level = 0

        self.colors = ["red", "green", "blue", "yellow"]
        self.color_buttons = {
            "red": tk.Button(self.master, bg="red", command=lambda: self.user_input("red"), height=5, width=10),
            "green": tk.Button(self.master, bg="green", command=lambda: self.user_input("green"), height=5, width=10),
            "blue": tk.Button(self.master, bg="blue", command=lambda: self.user_input("blue"), height=5, width=10),
            "yellow": tk.Button(self.master, bg="yellow", command=lambda: self.user_input("yellow"), height=5, width=10),
        }

        for button in self.color_buttons.values():
            button.pack(side=tk.TOP, padx=10, pady=5)

        self.label = tk.Label(self.master, text="Press 'Start' to begin!", font=("Arial Black", 16))
        self.label.pack(pady=20)

        self.start_button = tk.Button(self.master, text="Start Game", command=self.start_game, font=("Arial Black", 14))
        self.start_button.pack(pady=10)

    def start_game(self):
        self.level = 0
        self.sequence = []
        self.next_round()

    def next_round(self):
        self.level += 1
        self.user_sequence = []
        self.sequence.append(random.choice(self.colors))  # Add a new color to the sequence
        self.show_sequence()

    def show_sequence(self):
        for index, color in enumerate(self.sequence):
            self.master.after(index * 1000, self.highlight_color, color)

    def highlight_color(self, color):
        # Highlight the button by changing its background temporarily
        original_color = self.color_buttons[color]["bg"]
        self.color_buttons[color].config(bg="white")
        self.master.after(500, lambda: self.color_buttons[color].config(bg=original_color))

        if color == self.sequence[-1]:
            # After showing the sequence, enable user input
            self.label.config(text="Your turn!")

    def user_input(self, color):
        # Append the user's color choice to their sequence
        self.user_sequence.append(color)

        # Check if the user_sequence is empty (this prevents IndexError)
        if not self.sequence or len(self.user_sequence) == 0:
            return

        # Check the last user input against the corresponding item in the sequence
        if color != self.sequence[len(self.user_sequence) - 1]:
            messagebox.showinfo("Game Over", "Wrong color! Try again.")
            self.start_game()  # Restart the game
            return

        # If the user has inputted all colors in the current sequence
        if len(self.user_sequence) == len(self.sequence):
            messagebox.showinfo("Correct!", "Good job! Next round.")
            self.next_round()



class MainMenu:
    def __init__(self, master):
        self.bg_image = Image.open("C:/Users/kittu/OneDrive/Desktop/SHALEM/bg.jpg")
        self.bg_image = self.bg_image.resize((1600, 1000), Image.LANCZOS)  # Resize if necessary
        self.bg = ImageTk.PhotoImage(self.bg_image)

        # Optionally, use a Label to display the background image
        self.background_label = Label(master, image=self.bg)
        self.background_label.place(x=0, y=0, relwidth=1, relheight=1)

        self.master = master
        self.master.title("PyPlay Hub")
        self.master.geometry("400x400")

        self.label = tk.Label(self.master, text="CHOOSE A GAME TO PLAY:", font=("Arial Black", 20), fg="White", bg="#B89A6A")
        self.label.pack(pady=20)

        self.memory_button = tk.Button(self.master, text="Memory Match", command=self.start_memory_match, font=("Arial Black", 16), bg="#8e24aa", fg="White")
        self.memory_button.pack(pady=10)

        self.number_button = tk.Button(self.master, text="Number Guessing", command=self.start_number_guessing, font=("Arial Black", 16), bg="#8e24aa", fg="white")
        self.number_button.pack(pady=10)

        self.tic_tac_toe_button = tk.Button(self.master, text="Tic Tac Toe", command=self.start_tic_tac_toe, font=("Arial Black", 16), bg="#8e24aa", fg="white")
        self.tic_tac_toe_button.pack(pady=10)

        self.rock_paper_scissors_button = tk.Button(self.master, text="Rock Paper Scissors", command=self.start_rock_paper_scissors, font=("Arial Black", 16), bg="#8e24aa", fg="white")
        self.rock_paper_scissors_button.pack(pady=10)

        self.flashcard_quiz_button = tk.Button(self.master, text="Flashcard Quiz", command=self.start_flashcard_quiz, font=("Arial Black", 16), bg="#8e24aa", fg="white")
        self.flashcard_quiz_button.pack(pady=10)


        self.simon_says_button = tk.Button(self.master, text="Simon Says", command=self.start_simon_says_game, font=("Arial Black", 16), bg="#8e24aa", fg="white")
        self.simon_says_button.pack(pady=10)

    def start_memory_match(self):
        self.master.destroy()
        memory_match_window = tk.Tk()
        MemoryMatchGame(memory_match_window)
        memory_match_window.mainloop()

    def start_number_guessing(self):
        self.master.destroy()
        number_guessing_window = tk.Tk()
        NumberGuessingGame(number_guessing_window)
        number_guessing_window.mainloop()

    def start_tic_tac_toe(self):
        self.master.destroy()
        tic_tac_toe_window = tk.Tk()
        TicTacToe(tic_tac_toe_window)
        tic_tac_toe_window.mainloop()

    def start_rock_paper_scissors(self):
        self.master.destroy()
        rock_paper_scissors_window = tk.Tk()
        RockPaperScissors(rock_paper_scissors_window)
        rock_paper_scissors_window.mainloop()

    def start_flashcard_quiz(self):
        self.master.destroy()
        flashcard_quiz_window = tk.Tk()
        FlashcardQuiz(flashcard_quiz_window)
        flashcard_quiz_window.mainloop()

    def start_simon_says_game(self):
         self.master.destroy()
         new_window = tk.Tk()
         SimonSays(new_window)
         new_window.mainloop()

if __name__ == "__main__":
    root = tk.Tk()
    menu = MainMenu(root)
    root.mainloop()





