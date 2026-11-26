def get_password():
    password = input("What Is Your Password :") 
    return password 
def chack_length_password(password) :
    if len(password) >= 8 :
        return "Good Password" 
    else :
        return "Choose A password with length 8"
def chack_alphabet(password): 
    listt_word = []
    for word in password :
        listt_word.append(word) 
    if listt_word[0].islower(): 
        return "Choose A Capital Alphabet." 
    else :
        return "Good Password"
def chack_number(password):
    listt_number = []
    for number in password :
        if number.isdigit() :
            listt_number.append(int(number))     
    if len(listt_number) == 0 :
        return "You Must Use Number In The Password." 
    else :
        return "Good Password"         

pas = get_password() 
result_1 = chack_length_password(pas)
result_2 = chack_alphabet(pas)
result_3 = chack_number(pas) 
print(result_1)
print(result_2)
print(result_3) 