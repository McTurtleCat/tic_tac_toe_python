'''
Tic tac toe game.

Implementation of the tic-tac-toe game, otherwise known as X's and O's. This is
a command line game that accepts text input and generates text output.
'''


# Import to support enumerations
from enum import Enum

import random


class Square(Enum):
    '''
    Enumeration to define the options for each square of the board.
    '''

    EMPTY = 0
    X = 1
    O = 2


class Board:
    '''
    Class for current state of the board.

    Attributes:
        NumOfRows (int): Number of rows in the board (i.e the vertical size).
        NumOfCols (int): Number of columns in the board (i.e the horizontal size)
        NumOfSquares (int): Total number of squares on the board
    '''

    NumOfRows = 3  # Set to the standard board size
    NumOfCols = NumOfRows  # Make the board square
    NumOfSquares = NumOfRows * NumOfCols
    Squares = [Square.EMPTY] * NumOfSquares  # Create an empty board


    def ListIndex(self, row, col):
        '''
        Translate a board position to an index of the board squares list.

        Args:
            row (int): Vertical position of the board square (0 based).
            col (int): Horizontal position of the board square (0 based).

        Returns:
            int: Index of the specified square in the boards squares list.
        '''

        return ((row * self.NumOfRows) + col)


    def SetSquare(self, row, col, square):
        '''
        Set a specific square to a specified value.

        Set a square on the board, specified by row and column, to a specified
        value.

        Args:
            row (int): Vertical position of the board square (0 based).
            col (int): Horizontal position of the board square (0 based).
            square (Square): Current state of the specified board position.
        '''

        SquareListPosition = self.ListIndex(row, col) # Fixed: row, col order
        self.Squares[SquareListPosition] = square


    def GetSquare(self, row, col):
        '''
        Retrieve the value of a specific square by using the position (row/column)

        Args:
            row (int): Vertical position of the board square (0 based).
            col (int): Horizontal position of the board square (0 based).

        Returns:
            Square: Current state of the specified board position.
        '''

        SquareListPosition = self.ListIndex(row, col) # Fixed: row, col order

        return self.Squares[SquareListPosition] 

    def GameWin(self, square):
        '''
        Check the board to determine whether the specified square has a winning position. 
        A winning position is one where one of the following is true:
- a row where all the squares in the row are the same
- a column where all the squares in the column are the same
- or a diagonal from the top left to bottom right
- or a diagonal from the top right to bottom left

        Args:
            square (Square): Current state of the specified board position.

        Return:
            Win (Boolean): Decides if a winning position has been achieved 
        '''

        Win = False


        #Columns
        Win = Win or \
            (self.GetSquare(0, 0) == self.GetSquare(1, 0) == self.GetSquare(2, 0) == square) or \
            (self.GetSquare(0, 1) == self.GetSquare(1, 1) == self.GetSquare(2, 1) == square) or \
            (self.GetSquare(0, 2) == self.GetSquare(1, 2) == self.GetSquare(2, 2) == square)

        #rows
        Win = Win or \
            (self.GetSquare(0, 0) == self.GetSquare(0, 1) == self.GetSquare(0, 2) == square) or \
            (self.GetSquare(1, 0) == self.GetSquare(1, 1) == self.GetSquare(1, 2) == square) or \
            (self.GetSquare(2, 0) == self.GetSquare(2, 1) == self.GetSquare(2, 2) == square)

        #diagonals
        Win = Win or\
            (self.GetSquare(0, 0) == self.GetSquare(1, 1) == self.GetSquare(2, 2) == square) or\
            (self.GetSquare(0, 2) == self.GetSquare(1, 1) == self.GetSquare(2, 0) == square)


        return Win

    def Draw(self):
        '''
        Checks to see if the game is a draw
        The game is a draw when all squares have a value (Either X or O)

        Return:
            Draw (Boolean): Decides if a draw requirements have been met.
        '''

        Draw = False

        Draw = Draw or\
            (self.GetSquare (0, 0) != Square.EMPTY) and \
            (self.GetSquare (0, 1) != Square.EMPTY) and \
            (self.GetSquare (0, 2) != Square.EMPTY) and \
            (self.GetSquare (1, 0) != Square.EMPTY) and \
            (self.GetSquare (1, 1) != Square.EMPTY) and \
            (self.GetSquare (1, 2) != Square.EMPTY) and \
            (self.GetSquare (2, 0) != Square.EMPTY) and \
            (self.GetSquare (2, 1) != Square.EMPTY) and \
            (self.GetSquare (2, 2) != Square.EMPTY)

        return Draw

    def DisplayBoard(self):
        '''
        Displays the board
        Has a dictionary to assign enumeration values to their character representation
        Repeats while displaying the values for all squares row by row
        Creates a new line at the end of each row
        '''

        SquareDictionary = {
            Square.EMPTY: ".", 
            Square.X: "X", 
            Square.O: "O"
        }

        print("___")

        for Index, square in enumerate(self.Squares, start=1):
            SquareCharacter = SquareDictionary[square]
            print(SquareCharacter, end="")


            if Index % self.NumOfCols == 0:
                print()

class Player:

    def Turn(RandNumber):
        '''
        Creates the stating turn, and keeps track of the turn throughout the game

        Args:
            RandNumber (int): random number generated at the start and changed throughout to reflect the current turn.

        Returns:
            RandNumber (int): random number generated at the start and changed throughout to reflect the current turn.
            Letter (str (X or O)): The letter of who's turn it is
        '''

        Number = RandNumber % 2

        if Number == 1:
            Letter = Square.X

        elif Number == 0:
            Letter = Square.O

        RandNumber += 1

        print("It is's" ,Letter, " Turn\n ")

        return Letter, RandNumber

    def CheckSquare (board):
        '''
        Acts as the player turn
        Has input validation for the player turn to check if:
            the inputted value is only 2 characters long
            the square entered is empty 
        uses the functions LetterToCol/LetterToRow which changes the 2 letters to col/row format

        Args:
            board (object): The board of which the move will be made

        Returns:
            row (int): Vertical position of the board square (0 based).
            col (int): Horizontal position of the board square (0 based).
        '''

        print ("Input one of the following squares, Key: TL, TC, TR, ML, MC, MR, BL, BC, BR (e.g., TL = Top Left)")
         
        SquareCheck = False
        
        while SquareCheck == False:
            
            board.DisplayBoard()
            
            SquareInput = input("What square do you want to input? ").upper()
        
            if len(SquareInput) != 2:
                    print("\nInvalid input length. Please enter a 2-character code (e.g., TL, MC).")
                    continue

            col = Player.LetterToCol(SquareInput)
        
            row = Player.LetterToRow(SquareInput)
        
            if row == -1 or col == -1:
                continue
        
            SquareState = board.GetSquare(row, col)
            
            if SquareState != Square.EMPTY:
                print("\nSquare is not empty please re-enter")
        
            else:
                SquareCheck = True

        return row,col

    def Move(board, Letter, row ,col):
        '''
        Actually carries out the move made by the player/ computer

        Args:
            board (object): The board of which the move will be made
            Letter (str (X or O)): The letter of who's turn it is
            row (int): Vertical position of the board square (0 based).
            col (int): Horizontal position of the board square (0 based).
        '''

        board.SetSquare(row, col, Letter)
        board.DisplayBoard()


    def Computer(board):
        '''
        Acts as the Computer turn
        Does not have input validation for the turn as the computer only has set values to pick from
        (meaning there should be no outstanding values).
        uses the functions LetterToCol/LetterToRow which changes the 2 letters to col/row format
        
        Args:
            board (object): The board of which the move will be made

        Returns:
            row (int): Vertical position of the board square (0 based).
            col (int): Horizontal position of the board square (0 based).
        '''

        EmptySquare = False

        while EmptySquare == False:

            MovesDictionary = {0:"TL",1:"TC", 2:"TR", 3:"ML",4:"MC", 5:"MR", 6:"BL",7:"BC", 8:"BR"}

            DictionaryIndex = random.randint (0,8)

            RandomMove = MovesDictionary[DictionaryIndex]

            row = Player.LetterToRow(RandomMove)
            col = Player.LetterToCol(RandomMove)

            SquareState = board.GetSquare(row, col)

            if SquareState == Square.EMPTY:
                EmptySquare = True

        return row,col

    def LetterToRow(SquareInput):
        '''
        Changes the first letter to its corresponding row.
        Also if the letter doesn't match any it displays an error and asks the user to re-enter.

        Args:
            SquareInput (str): the inputted value from the user of the square they want to input.

        Return:
            row (int): Vertical position of the board square (0 based).
        '''

        if SquareInput[0] == "T":
            row = 0
                                    
        elif SquareInput[0] == "M":
            row = 1
                                    
        elif SquareInput[0] == "B":
            row = 2

        else:
            print("Invalid row, please start with T, M or B.")
            row = -1

        return row

    def LetterToCol(SquareInput):
        '''
        Changes the second letter to its corresponding col.
        Also if the letter doesn't match any it displays an error and asks the user to re-enter.
        
        Args:
            SquareInput (str): the inputted value from the user of the square they want to input.

        Return:
            col (int): horizontal position of the board square (0 based).
        '''

        if SquareInput[1] == "L":
            col = 0
                
        elif SquareInput[1] == "C":
            col = 1
                
        elif SquareInput[1] == "R":
            col = 2

        else:
            print("Invalid column, please end with L, C or R.")
            col = -1 

        return col

class PlayingGame:
    """
    Class managing the game loop, game modes, win/draw states, and restarts.

    Attributes:
        board (Board): The active game board instance.
    """

    def __init__(self):
        """
        Initialize a new game session and create the game board.
        """
 
        print("Tic tac toe game")

        self.board = Board()
 
    def PlayPlayer(self):
        """
        Player's turn (Human) to get valid row and column.

        Returns:
            - row (int): Vertical position of the board square (0-based).
            - col (int): Horizontal position of the board square (0-based).
        """

        row, col = Player.CheckSquare(self.board)
        return row, col

    def PlayComputer(self):
        """
        Computer player's turn to get random row and column.

        Returns:
            tuple: A tuple containing:
                - row (int): Vertical position of the board square (0-based).
                - col (int): Horizontal position of the board square (0-based).
        """

        row, col = Player.Computer(self.board)
        return row, col

    def GameOver(self, winX, winO, Draw, board):
        """
        Check if either player has won or if the game has ended in a draw.

        Args:
            winX (bool): Current win status for Player X.
            winO (bool): Current win status for Player O.
            Draw (bool): Current draw status of the game.
            board (Board): The active game board.

        Returns:
            updated booleans for (winX, winO, Draw).
                -winX (bool): Current win status for Player X.
                -winO (bool): Current win status for Player O.
                -Draw (bool): Current draw status of the game.
        """

        winX = board.GameWin(Square.X)
        winO = board.GameWin(Square.O)
        Draw = board.Draw()

        if winX == True:
            print("Player X has won")
        elif winO == True:
            print("Player O has won")
        elif Draw == True:
            print("The game is a draw")

        return winX, winO, Draw

    def PlayAgain(self):
        """
        asks the user to decide whether to play another game.

        Returns:
            bool: True if the user wants to restart, False otherwise.
        """

        Restart = False
        PlayInput = input("Do you want to play again (yes or no): ").upper()

        while PlayInput != "YES" and PlayInput != "Y" and PlayInput != "NO" and PlayInput != "N":
            PlayInput = input("Do you want to play again (yes or no): ").upper()
            
        if PlayInput == "YES" or PlayInput == "Y":
            Restart = True

        return Restart

    def GameStart(self, board):
        """
        Reset the board and initialize game state variables and game mode.

        Args:
            board (Board): The board instance to reset.

        Returns:
            Initialized game variables (RandNumber, winX, winO, Draw, Index, Restart, GameMode).
            -RandNumber (int): random number generated at the start and changed throughout to reflect the current turn.
            -winX (bool): Current win status for Player X.
            -winO (bool): Current win status for Player O.
            -Draw (bool): Current draw status of the game.
            -Restart (bool): Boolean keeping the main game loop active until the player exits (initialized to True).
            -GameMode (int): The validated mode selected by the user (1: Player/Player 2:Player/Comp 3: Comp/Comp).
        """
         
        board.Squares = [Square.EMPTY] * board.NumOfSquares
        RandNumber = random.randint(1, 2)
        winX = board.GameWin(Square.X)
        winO = board.GameWin(Square.O)
        Draw = board.Draw()
        Index = 0
        Restart = True

        GameMode = int(input("What game mode do you want to play? Player vs Player enter 1, Player vs Computer enter 2, Computer vs Computer enter 3: "))

        while GameMode != 1 and GameMode != 2 and GameMode != 3:
            GameMode = int(input("please re-enter what game mode do you want to play? Player vs Player enter 1, Player vs Computer enter 2, Computer vs Computer enter 3: "))

        return RandNumber, winX, winO, Draw, Index, Restart, GameMode


    def GameMain(self):
        """
        Run the main game loop until a win, draw, or player exit occurs.
        """

        RandNumber, winX, winO, Draw, Index, Restart, GameMode = self.GameStart(self.board)

        while winX == False and winO == False and Draw == False and Index < 9 and Restart == True:
            Letter, RandNumber = Player.Turn(RandNumber)

            if GameMode == 1:
                row, col = self.PlayPlayer()
            elif GameMode == 2:
                if Letter == Square.X:
                    row, col = self.PlayPlayer()
                else:
                    row, col = self.PlayComputer()
            elif GameMode == 3:
                row, col = self.PlayComputer()
        
            Player.Move(self.board, Letter, row, col) 
            winX, winO, Draw = self.GameOver(winX, winO, Draw, self.board) 
            Index += 1

            if winX == True or winO == True or Draw == True:
                Restart = self.PlayAgain()
                if Restart == True:
                    RandNumber, winX, winO, Draw, Index, Restart, GameMode = self.GameStart(self.board)

        print("Thank you for playing") 


def main():
    """
    Instantiate and start the tic-tac-toe game.
    """

    game = PlayingGame()
    game.GameMain()

# Entry point for the program, if run as a script
if __name__ == "__main__":
    main()