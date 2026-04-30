##  This project will mimic a very popular casino slots game
##  Dragon slots in short will allow for matches in a 5x3 grid
##  This version of slots allows for bigger wins and higher credit reward. User starts with 500 credits
import msvcrt
import random
import sys
from collections import Counter


##  Spin possibilites
paytable = {
    "  9  ": {"payout": {3: 0.70, 4: 0.80, 5: 0.90, 6: 1.00}},
    " 10  ": {"payout": {3: 0.80, 4: 0.90, 5: 1.00, 6: 1.10}},
    "  A  ": {"payout": {3: 0.90, 4: 1.00, 5: 1.10, 6: 1.20}},
    "  J  ": {"payout": {3: 1.00, 4: 1.10, 5: 1.20, 6: 1.30}},
    "  Q  ": {"payout": {3: 1.10, 4: 1.20, 5: 1.30, 6: 1.40}},
    "  K  ": {"payout": {3: 1.20, 4: 1.30 ,5: 1.40, 6: 1.50}},
    " ORB ": {"payout": None}
}

orb_rewards = {
    "Mini ": {"value": 2}, 
    "Minor": {"value": 5}, 
    "Major": {"value": 10}, 
    "Grand": {"value": 20}
}

##  Builds on the structure of how a spin words, and other actions
class spin_action():
    def __init__(self):
        self.grid = [] 
        for row in range(5):
            rowGrid = []
            for column in range(3):
                rowGrid.append(random.choice(list(paytable.keys())))
            self.grid.append(rowGrid)

def losing_scenario():
    print("Out of credits. You lose!")
    sys.exit()

def get_key ():
    return msvcrt.getch().decode('utf-8').lower()
    
def grid_layout(grid):
    print("-------------------")
    for row in grid:
        print("|" + "|".join(row) + "|")
        print("-------------------")

def get_payout(grid, wager):
    total = 0
    all_symbols = [symbol for row in grid for symbol in row]
    counts = Counter(all_symbols)
    for symbol, count in counts.items():
        if symbol == " ORB ":
            continue
        if symbol in paytable:
            for threshold in sorted(paytable[symbol]["payout"].keys(), reverse= True):
                if count >= threshold:
                    calculated_pay = paytable[symbol]["payout"][threshold] * wager
                    total += calculated_pay
                    break
    return total

#  Builds a bonus game if 6 ORBS appear

class orb_bonus():
    def __init__(self, wager):
        self.wager = wager
        self.board = []
        self.respin = 3
    def hold_and_spin(self, grid):
        all_symbols = [symbol for row in grid for symbol in row]
        counts = Counter(all_symbols)
        if counts[" ORB "] >= 6:
            for row_index, row in enumerate(grid):
                for col_index, symbol in enumerate(row):
                    if symbol == " ORB ":
                        self.board.append({
                            "position": (row_index, col_index),
                            "value": random.uniform(0.5, 3.0) * self.wager
                        })
            while self.respin > 0:
                new_orb = False
                slot_taken = [orb["position"] for orb in self.board]
                for row_index, row in enumerate(grid):
                    for col_index, symbol in enumerate(row):
                        if(row_index, col_index) not in slot_taken:
                            new_symbol = random.choice(list(paytable.keys()))
                            if new_symbol == " ORB ":
                                self.board.append({
                                    "position": (row_index, col_index),
                                    "value": random.uniform(0.5, 3.0) * self.wager
                                })
                                new_orb = True
                                self.respin = 3
                if not new_orb:
                    self.respin -= 1
        total = 0
        for orb in self.board:
            total += orb["value"]
        return total


def main():
    ## Initial Credits and start
    credits =  500
    wager = int(input("Please enter wager amount: "))

    ## Catch case for over spending
    while wager > credits: 
        print(f"You are over spending, please enter amount equal to or lower than {credits}")
        wager = int(input("Please enter wager amount: "))
        if wager <= credits:
          break

    while True:
        credits -= wager
        spin = spin_action()
        grid = spin.grid
        grid_layout(grid)
        payout = get_payout(grid, wager)
        credits += payout
        bonus = orb_bonus(wager)
        bonus_payout = bonus.hold_and_spin(grid)
        if bonus_payout:
            credits += bonus_payout

        print(f"Credits: ${credits}")
        print("[n]ew wager  [r]espin  [b]et max  [q]uit")
        key = get_key()
        if key == "n":
            wager = int(input("Please enter wager amount: "))
            while wager > credits: 
             print(f"You are over spending, please enter amount equal to or lower than {credits}")
             wager = int(input("Please enter wager amount: "))
             if wager <= credits:
                break
        if key == "r":
          credits -= wager
        if key == "b":
          wager = credits
          credits = 0
        if key == "q":
            sys.exit()
        if credits <= 0:
            losing_scenario()
main()