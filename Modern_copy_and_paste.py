import keyboard
import pyperclip


Run = True
CounterForGet = 0
counter = 0


with open("le.txt", 'w'):
    pass


def Get_Text():
    global counter 
    counter+= 1
    if pyperclip.paste() and counter == 1:  
       with open("le.txt", 'a') as new_file:  # Opens the le.txt file and adds text
            new_file.write(f"{counter}) {pyperclip.paste()}")
            Run = True  
            pyperclip.copy("")  # Clears your clipboard 
    if counter >= 2:  
        with open("le.txt", 'a') as new_file:
            new_file.write(f"\n{counter}) {pyperclip.paste()}")  # Makes sure indenting looks nice inside the le.txt file
            Run = True
            pyperclip.copy("")
    if not pyperclip.paste(): 
        return('There is nothing to paste')  # if you have nothing to paste, then print.


def get_1():
    global CounterForGet
    try:
        with open("le.txt", 'r') as new_file: 
            while True:
                char = new_file.read()
                CounterForGet+=1
                start = "1)"  # This is where you want info from
                end = "2)"  # This is where new info starts
                start_pos = char.find(start)  # find the pos of the text
                end_pos = char.find(end, start_pos)
                if end_pos == -1:
                    end_pos = len(char)
                if start_pos != -1 and end_pos != -1: 
                    extract = char[start_pos + 2 : end_pos]  # Gets the actual text inside 
                    pyperclip.copy(extract)  # pastes it to your clipboard
                if not char:
                    break
                Run = True
    except FileExistsError:
        pass

# // The code above is repeated down bellow //

def get_2():
    global CounterForGet
    try:
        with open("le.txt", 'r') as new_file: 
            while True:
                char = new_file.read()
                CounterForGet+=1
                start = "2)"
                end_2 = "3)"
                start_pos = char.find(start)
                end_pos = char.find(end_2, start_pos)
                if end_pos == -1:
                    end_pos = len(char)
                if start_pos != -1 and end_pos != -1: 
                    extract = char[start_pos + 2 : end_pos]
                    pyperclip.copy(extract)
                 
               
                if not char:
                    break
              
                Run = True
    except FileExistsError:
        pass


def get_3():
    global CounterForGet
    try:
        with open("le.txt", 'r') as new_file: 
            while True:
                char = new_file.read()
                CounterForGet+=1
                start = "3)"
                end_2 = "4)"
                start_pos = char.find(start)
                end_pos = char.find(end_2, start_pos)
                if end_pos == -1:
                    end_pos = len(char)
                if start_pos != -1 and end_pos != -1: 
                    extract = char[start_pos + 2 : end_pos]
                    pyperclip.copy(extract)
                if not char:
                    break
                Run= True
    except FileExistsError:
        pass



# // This function is for deleting rows of info //
def Del_3():
    global extract, counter
    with open("le.txt", 'r') as new_file: 
        while True:
            char = new_file.read()
            start = f"{counter})"
            end_2 = f"{counter+1})"
            start_pos = char.find(start)
            end_pos = char.find(end_2, start_pos)
            if end_pos == -1:
                end_pos = len(char)
            if start_pos != -1 and end_pos != -1: 
                extract = char[start_pos : end_pos]
            if not char:
                break
            Run = True
    
    
    with open('le.txt', 'r') as new_file: 
        lines = new_file.read()
        counter-=1
    

    lines = lines.replace(extract, '')
    with open("le.txt", 'w') as new_file:

        new_file.write(lines)

# // This function is for deleting everything // 
def Del_all():
    global counter
    

    with open('le.txt', 'r') as new_file:
        text = new_file.read()
    text = text.replace(text, "")
    counter=0


    with open ("le.txt", 'w') as new_file:
        new_file.write(text)

# // Tracks keyboard //
while True:
    try:
        if Run:
            keyboard.add_hotkey('ctrl + s + 1', get_1)
            keyboard.add_hotkey('ctrl + s + 2', get_2)
            keyboard.add_hotkey('ctrl + s + 3', get_3)
            keyboard.add_hotkey('ctrl + c + s', Get_Text)
            keyboard.add_hotkey('ctrl + c + d', Del_3)
            keyboard.add_hotkey('ctrl + d', Del_all )
            Run = False
           
            
    except:
        break
    
             
# // This code will be updated with a custom key so that common characters aren't being used such as "2)" or "3)"//
 

