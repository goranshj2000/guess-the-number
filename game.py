from random import randint

from pyscript import document, when

guess_input = document.querySelector("#guess")
submit_button = document.querySelector("#submit-guess")
again_button = document.querySelector("#play-again")
result = document.querySelector("#result")

secret = randint(1, 10)


@when("submit", "#guess-form")
def check_guess(event):
    # Keep the form on this page so Python can show a hint.
    event.preventDefault()
    guess = int(guess_input.valueAsNumber)

    if guess < secret:
        result.textContent = "Too low. Try a higher number."
    elif guess > secret:
        result.textContent = "Too high. Try a lower number."
    else:
        result.textContent = f"You got it! The number was {secret}."
        guess_input.disabled = True
        submit_button.disabled = True
        again_button.hidden = False
        again_button.focus()
        return

    guess_input.value = ""
    guess_input.focus()


@when("click", "#play-again")
def start_round(event):
    global secret
    secret = randint(1, 10)
    guess_input.value = ""
    guess_input.disabled = False
    submit_button.disabled = False
    again_button.hidden = True
    result.textContent = "New round. Make a guess!"
    guess_input.focus()


document.querySelector("#controls").disabled = False
result.textContent = "Make your first guess."
