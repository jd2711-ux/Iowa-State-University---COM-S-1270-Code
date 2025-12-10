# Jackson McCarty           11/05/25
# This code fixes a math file and makes the equations correct

import pytest 
from rockPaperScissors import generateComputerMove, determineWinner, playRound 


def test_generateComputerMove():
    for i in range(20):
        move=generateComputerMove()
        assert move in ["Rock","Paper","Scissors"]

def test_determineWinner_rock_paper():
    assert determineWinner("Rock","Paper")=="Paper"

def test_determineWinner_R_S