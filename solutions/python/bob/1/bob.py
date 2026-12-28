def response(hey_bob):
    hey_bob = hey_bob.rstrip()
    if hey_bob.endswith('?') and hey_bob.isupper():
        return "Calm down, I know what I'm doing!"
    elif hey_bob.endswith('?'):
        return "Sure."
    elif hey_bob.isupper():
        return "Whoa, chill out!"
    elif len(hey_bob) == 0:
        return "Fine. Be that way!"
    return "Whatever."
        
