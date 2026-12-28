def convert(number):
    raindrop_sound = ''
    if number % 3 == 0:
        raindrop_sound = raindrop_sound + 'Pling'
    if number % 5 == 0:
        raindrop_sound = raindrop_sound + 'Plang'
    if number % 7 == 0:
        raindrop_sound = raindrop_sound + 'Plong'
    return raindrop_sound or str(number) 
