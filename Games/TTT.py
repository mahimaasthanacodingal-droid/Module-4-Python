theboard={'9': ' ', '8': ' ', '7': ' ',
          '6': ' ', '5': ' ', '4': ' ',
          '3': ' ', '2': ' ', '1': ' '}

key=[]

for k in theboard:
    key.append(k)

def printboard(board):
    print(board['9']+ ' | ' + board['8']+ ' | ' + board['7'] )
    print('--+---+--')
    print(board['6']+ ' | ' + board['5']+ ' | ' + board['4'] )
    print('--+---+--')
    print(board['3']+ ' | ' + board['2']+ ' | ' + board['1'] )

def game():
    turn='X'
    count=0
    for i in range(10):
        printboard(theboard)
        move= input(f"Where do you want to move {turn}: " )
        if theboard[move]==' ':
            theboard[move]=turn
            count+=1
            if count==10:
                break
        else:
            print("That spot is already full\n where do you want to move instead: ")
            continue

        if count>=5:
            if theboard['9']==theboard['8']==theboard['7']!=' ':
                printboard(theboard)
                print("Game over")
                print("player " + turn +' has won the game')
                break
            elif theboard['6']==theboard['5']==theboard['4']!=' ':
                printboard(theboard)
                print("Game over")
                print("player " + turn +' has won the game')
                break
            elif theboard['3']==theboard['2']==theboard['1']!=' ':
                printboard(theboard)
                print("Game over")
                print("player " + turn +' has won the game')
                break
            elif theboard['9']==theboard['6']==theboard['3']!=' ':
                printboard(theboard)
                print("Game over")
                print("player " + turn +' has won the game')
                break
            elif theboard['8']==theboard['5']==theboard['2']!=' ':
                printboard(theboard)
                print("Game over")
                print("player " + turn +' has won the game')
                break
            elif theboard['1']==theboard['4']==theboard['7']!=' ':
                printboard(theboard)
                print("Game over")
                print("player " + turn +' has won the game')
                break
            elif theboard['9']==theboard['5']==theboard['1']!=' ':
                printboard(theboard)
                print("Game over")
                print("player " + turn +' has won the game')
                break
            elif theboard['3']==theboard['5']==theboard['7']!=' ':
                printboard(theboard)
                print("Game over")
                print("player " + turn +' has won the game')
                break
        if turn=='X':
            turn='O'
        else:
            turn='X'
    if count==10:
        print("\n Game over \n No one won, Its a tie")
    restart=input("Do you want to play again(y or n): ")
    if restart=='y' or restart=='Y':
        for k in key:
            theboard[k]=' '
        game()
    else:
        print("Wish you had fun \ncome back later")

if __name__=='__main__':
    game()


    