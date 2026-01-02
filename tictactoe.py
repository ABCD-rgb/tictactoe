"""
Tic Tac Toe Player
"""

import copy
import math

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    if terminal(board): return

    numX = 0
    numO = 0
    for i in board:
        for j in i:
            if j == X: numX += 1
            elif j == O: numO += 1
                
    if numX <= numO: return X
    return O


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    if terminal(board): return
    
    possibleActions = []
    for i in range(len(board)):
        for j in range(len(board[i])):
            if board[i][j] == EMPTY: possibleActions.append((i, j))
    return possibleActions


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    newBoard = copy.deepcopy(board)
    if board[action[0]][action[1]] != EMPTY:
        raise ValueError 
    else:
        newBoard[action[0]][action[1]] = player(board)
    return newBoard


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    # check diagonal 
    diag1 = [board[0][0], board[1][1], board[2][2]]
    if set(diag1) == {X}: return X
    if set(diag1) == {O}: return O
    diag2 = [board[0][2], board[1][1], board[2][0]]
    if set(diag2) == {X}: return X
    if set(diag2) == {O}: return O
    for i in range(len(board)):
       # check row
       row = [board[i][0], board[i][1], board[i][2]]
       if set(row) == {X}: return X
       if set(row) == {O}: return O
       # check col
       col = [board[0][i], board[1][i], board[2][i]]
       if set(col) == {X}: return X
       if set(col) == {O}: return O
    return None


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    if winner(board) == X or winner(board) == O: return True
    for i in board:
        for j in i:
            # there is still space left to be occupied
            if j == EMPTY: return False
    return True


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    if winner(board) == X: return 1
    elif winner(board) == O: return -1
    else: return 0


# gets the value of a board
def value(board, plyr):
    if terminal(board): return utility(board)
    plyr = player(board)
    if plyr == X:
        possible = []
        for action in actions(board):
            v = value(result(board, action), plyr)
            if v == 1: return v
            possible.append(v)
        return max(possible)
    if plyr == O:
        possible = []
        for action in actions(board):
            v = value(result(board, action), plyr)
            if v == -1: return v
            possible.append(v)
        return min(possible)
    

def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    if terminal(board): return None    
    plyr = player(board)
    # print("\tturn:", plyr)
    choice = (-1, -1)
    if plyr == X:
        if board == initial_state(): return (0,0) # so that it does need to process all possible actions when board still empty
        weightChoice = float('-inf')
        for action in actions(board):
            weight = value(result(board, action), plyr) 
            # print("weight of", action, ":", weight)
            if weight > weightChoice:
                weightChoice = weight
                choice = action
    if plyr == O:
        weightChoice = float('inf')
        for action in actions(board):
            weight = value(result(board, action), plyr) 
            # print("weight of", action, ":", weight)
            if weight < weightChoice:
                weightChoice = weight
                choice = action
    # print("\n===========")
    return choice

