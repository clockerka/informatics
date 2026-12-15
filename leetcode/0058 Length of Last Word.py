def length_of_last_word(s):
    schet = 0
    last = 0
    for i in s:
        if i == " ":
            schet = 0
        else:
            schet += 1
            last = schet
    return last
