def troublesome_keys(keys_pressed, letters_displayed):
    silly_key = None
    wrong_letter = None
    quiet_key = None

    for i in range(min(len(keys_pressed), len(letters_displayed))):
        key_pressed = keys_pressed[i]
        letter_displayed = letters_displayed[i]

        if key_pressed != letter_displayed:
            if silly_key is None:
                silly_key = key_pressed
                wrong_letter = letter_displayed
            else:
                quiet_key = key_pressed

    print(f"{silly_key} {wrong_letter}")
    if quiet_key is not None and quiet_key != silly_key:
        print(quiet_key)
    else:
        print("-")

keys_pressed = input().strip()
letters_displayed = input().strip()

troublesome_keys(keys_pressed, letters_displayed)


