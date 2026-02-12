# Text based slot machine
# Player will deposit a certain amount of money
# We'er going to allow player to bet on either 1, 2, 3 lines of slot machine
# Then we'er going to determine if they win
# if they got any line, we will multiply their bet by the value of the line and Add that to their balance
# Allow them to keep playing until CASH OUT or RUN OUT OF MONEY

import random

MAX_LINES = 3
MAX_BET = 100
MIN_BET = 1

ROWS = 3
COLS = 3

symbol_count = {
    "💎": 2,
    "💰": 4,
    "💵": 6,
    "🎁": 8
}

symbol_values = {
    "💎": 5,
    "💰": 4,
    "💵": 3,
    "🎁": 2
}


def check_winnings(columns, lines, bet, values):
    winnings = 0
    winning_lines = []
    for line in range(lines):
        symbol = columns[0][line]
        for column in columns:
            symbol_to_check = column[line]
            if symbol != symbol_to_check:
                break
        else:
            winnings += values[symbol] * bet
            winning_lines.append(line + 1)

    return winnings, winning_lines



def get_slot_machine_spin(rows, cols, symbols):
    all_symbols = []
    for symbol, symbol_count in symbols.items():
        for _ in range(symbol_count): 
            all_symbols.append(symbol) 

    columns = [] 
    for _ in range(cols):
        column = []
        current_symbols = all_symbols[:]
        for _ in range(rows):
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)

        columns.append(column)

    return columns


def deposit():
    while True:
        try:
            amount = int(input("How much money you want to deposit? $"))
            if amount > 0:
                break
            else:
                print("please Enter amount greater then Zero")
        except ValueError:
            print("Please Enter a number")

    return amount

def get_number_of_lines():
    while True:
        try:
            line = int(input("Enter the number of line to bet on (1-" + str(MAX_LINES) + ")? "))
            if 1 <= line <= MAX_LINES:
                break
            else:
                print(f"please Enter a valid number of lines")
        except ValueError:
            print("Please Enter a number")

    return line

def get_bet():
    while True:
        try:
            bet = int(input("How much would you like to bet on each line? $"))
            if MIN_BET <= bet <= MAX_BET:
                break
            else:
                print(f"Amount should be between ${MIN_BET} - ${MAX_BET}")
        except ValueError:
            print("Please Enter a number")
    
    return bet


def print_slot_machine(columns):   
    for row in range(len(columns[0])):   
        for i, column in enumerate(columns):
            if i != len(columns) -1:
                print(column[row], end=" | ")
            else:
                print(column[row], end="")
        print()


def spin(balance):
    
    lines = get_number_of_lines()
    while True:
        bet = get_bet()
        total_bet = lines * bet
        if total_bet > balance:
            print(f"You do not have enough to bet that amount, you current balance is ${balance}")
        else:
            break

    print(f"you are betting ${bet} on {lines} lines. Total bet is equal to ${total_bet}")

    slots = get_slot_machine_spin(ROWS, COLS, symbol_count)  
    print_slot_machine(slots)     
    winnings, winning_lines = check_winnings(slots, lines, bet, symbol_values)
    print(f"You Win! ${winnings}")     
    print(f"You won on lines:", *winning_lines)
    return winnings - total_bet


def main():
    balance = deposit()
    while True:
        print(f"Current balance is ${balance}")
        answer = input("Press enter to spin  (q to quit).")
        if answer == "q":
            break
        balance += spin(balance)

    print(f"You left with ${balance}")

    
    
main()