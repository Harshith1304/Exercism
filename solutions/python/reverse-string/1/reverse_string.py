def reverse(text):
    reverse_text = ''
    counter = len(text) -1
    while counter >= 0:
        reverse_text = reverse_text + text[counter]
        counter = counter - 1
    return reverse_text
