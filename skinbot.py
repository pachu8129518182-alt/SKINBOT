def get_response(message):

    message = message.lower()

    if "pimple" in message or "acne" in message:
        return ("Pimples can have several causes. "
            "Use gentle skincare and avoid squeezing them. "
            "A dermatologist can help with persistent acne.")

    elif "blackhead" in message:
        return ("Blackheads are common. "
            "Use gentle cleansing and avoid scrubbing.")

    elif "dry skin" in message:
        return ("A gentle, fragrance-free moisturiser "
            "may help with dry skin.")

    elif "sunscreen" in message:
        return ("Use broad-spectrum SPF 30 or higher "
            "and reapply as directed.")
    elif "else" in message:
        return "wash your face in clean little cold water in the morning.I hope it will help to clean your face and reduce your skin problems"


    elif "hello" in message or "hi" in message:
        return "Hello! 🌿 Welcome to SKINBOT. How can I help?"
    elif "Thank you" in message or "owe"in message:
        return "welcome soo much . glad i could help .Any more concerns?"

    else:
        return ("Ops i couldn't get you "
            "Tell me again.")
