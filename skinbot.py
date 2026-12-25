def get_response(message):

    message = message.lower().strip()

    responses = {

        "greeting": "Hello! 🌿 Welcome to SKINBOT. What skincare topic would you like to learn about?",

        "acne": "Pimples and acne are common. Use gentle skincare, avoid squeezing pimples, and consult a dermatologist if they persist.",

        "blackheads": "Blackheads are common. Gentle cleansing may help. Avoid squeezing or harsh scrubbing.",

        "whiteheads": "Whiteheads are common clogged pores. Gentle cleansing and non-comedogenic skincare may help.",

        "dark circles": "Dark circles can have several causes, including genetics, sleep patterns and allergies. If they are persistent or concerning, ask a healthcare professional.",

        "dryness": "For dry skin, try a gentle cleanser and fragrance-free moisturiser. Avoid very hot water.",

        "oily skin": "For oily skin, use a gentle cleanser and lightweight, non-comedogenic moisturiser. Avoid over-washing.",

        "sunburn": "For mild sunburn, cool the skin with a cool damp cloth and stay out of direct sunlight while it heals. Seek medical advice for severe symptoms or blistering.",

        "burn marks": "Marks after a burn need proper assessment. Do not apply lemon, toothpaste or harsh home remedies. Ask a healthcare professional, especially if the burn is recent or not healed.",

        "itching": "Itching can have many causes. Avoid scratching and stop using any new product that seems to irritate your skin. Seek medical advice if it persists.",

        "rash": "Rashes can have different causes. Avoid applying random products. A healthcare professional can help identify the cause.",

        "sunscreen": "Broad-spectrum SPF 30 or higher sunscreen helps protect skin from UV rays. Reapply as directed on the label.",

        "dark spots": "Dark spots can have different causes. Sun protection is important. A dermatologist can suggest suitable options.",

        "uneven skin tone": "Uneven skin tone can have several causes. Gentle skincare and sun protection are useful basics.",

        "sensitive skin": "For sensitive skin, choose gentle, fragrance-free products and introduce new products carefully.",

        "cracked lips": "A plain, fragrance-free lip balm may help with dry lips. Avoid licking your lips frequently.",

        "skin redness": "Redness may be caused by irritation or other skin conditions. Use gentle products and seek medical advice if it continues.",

        "pores": "Pores are a normal part of skin. Gentle cleansing can help keep skin clean. You cannot permanently remove pores.",

        "skin care routine": "A simple skincare routine includes gentle cleansing, moisturising and daytime sunscreen.",

        "thank": "You're very welcome! 🌿 Happy to help.",

    }

    if "hello" in message or "hi" in message:
        return responses["greeting"]

    for keyword, answer in responses.items():
        if keyword in message:
            return answer

    return (
        "I'm still learning! 🌱 Try asking me about "
        "acne, dark circles, dryness, sunburn, burn marks, "
        "blackheads, oily skin, itching or sunscreen. "
        "For persistent or concerning skin problems, "
        "please consult a qualified dermatologist."
    )def get_response(message):

    message = message.lower().strip()

    responses = {

        "greeting": "Hello! 🌿 Welcome to SKINBOT. What skincare topic would you like to learn about?",

        "acne": "Pimples and acne are common. Use gentle skincare, avoid squeezing pimples, and consult a dermatologist if they persist.",

        "blackheads": "Blackheads are common. Gentle cleansing may help. Avoid squeezing or harsh scrubbing.",

        "whiteheads": "Whiteheads are common clogged pores. Gentle cleansing and non-comedogenic skincare may help.",

        "dark circles": "Dark circles can have several causes, including genetics, sleep patterns and allergies. If they are persistent or concerning, ask a healthcare professional.",

        "dryness": "For dry skin, try a gentle cleanser and fragrance-free moisturiser. Avoid very hot water.",

        "oily skin": "For oily skin, use a gentle cleanser and lightweight, non-comedogenic moisturiser. Avoid over-washing.",

        "sunburn": "For mild sunburn, cool the skin with a cool damp cloth and stay out of direct sunlight while it heals. Seek medical advice for severe symptoms or blistering.",

        "burn marks": "Marks after a burn need proper assessment. Do not apply lemon, toothpaste or harsh home remedies. Ask a healthcare professional, especially if the burn is recent or not healed.",

        "itching": "Itching can have many causes. Avoid scratching and stop using any new product that seems to irritate your skin. Seek medical advice if it persists.",

        "rash": "Rashes can have different causes. Avoid applying random products. A healthcare professional can help identify the cause.",

        "sunscreen": "Broad-spectrum SPF 30 or higher sunscreen helps protect skin from UV rays. Reapply as directed on the label.",

        "dark spots": "Dark spots can have different causes. Sun protection is important. A dermatologist can suggest suitable options.",

        "uneven skin tone": "Uneven skin tone can have several causes. Gentle skincare and sun protection are useful basics.",

        "sensitive skin": "For sensitive skin, choose gentle, fragrance-free products and introduce new products carefully.",

        "cracked lips": "A plain, fragrance-free lip balm may help with dry lips. Avoid licking your lips frequently.",

        "skin redness": "Redness may be caused by irritation or other skin conditions. Use gentle products and seek medical advice if it continues.",

        "pores": "Pores are a normal part of skin. Gentle cleansing can help keep skin clean. You cannot permanently remove pores.",

        "skin care routine": "A simple skincare routine includes gentle cleansing, moisturising and daytime sunscreen.",

        "thank": "You're very welcome! 🌿 Happy to help.",

    }

    if "hello" in message or "hi" in message:
        return responses["greeting"]

    for keyword, answer in responses.items():
        if keyword in message:
            return answer

    return (
        "I'm still learning! 🌱 Try asking me about "
        "acne, dark circles, dryness, sunburn, burn marks, "
        "blackheads, oily skin, itching or sunscreen. "
        "For persistent or concerning skin problems, "
        "please consult a qualified dermatologist."
    )
