full_dot = '●'
empty_dot = '○'

def create_character(name, strength, intelligence, charishma):
    if not(isinstance(name, str)):
        return 'The character name should be a string'
    elif name == '':
        return 'The character should have a name'
    elif len(name) > 10:
        return 'The character name is too long'
    elif ' ' in name:
        return 'The character name should not contain spaces'
    elif not(isinstance(strength, int)) or not(isinstance(intelligence, int)) or not(isinstance(charishma, int)):
        return 'All stats should be integers'
    elif (strength < 1 or intelligence < 1 or charishma < 1):
        return 'All stats should be no less than 1'
    elif (strength > 4 or intelligence > 4 or charishma > 4):
        return 'All stats should be no more than 4'
    elif (strength + intelligence + charishma) != 7:
        return 'The character should start with 7 points'
    else:
        return f'{name}\nSTR {(full_dot * strength)+((10 - strength) * empty_dot)}\nINT {(full_dot * intelligence)+((10 - intelligence) * empty_dot)}\nCHA {(full_dot * charishma)+((10 - charishma) * empty_dot)}'
    
print(create_character('ren', 4, 2, 1))