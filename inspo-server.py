import zmq
import random
import json

quotes = [
    {
        "quote": "The unexamined life is not worth living.",
        "author": "Socrates"
    },
    {
        "quote": "The only true wisdom is in knowing you know nothing.",
        "author": "Socrates"
    },
    {
        "quote": "I think, therefore I am.",
        "author": "René Descartes"
    },
    {
        "quote": "The most difficult thing in life is to know yourself.",
        "author": "Thales"
    },
    {
        "quote": "The mind is not a vessel to be filled, but a fire to be kindled.",
        "author": "Plutarch"
    },
    {
        "quote": "Life can only be understood backwards; but it must be lived forwards.",
        "author": "Søren Kierkegaard"
    },
    {
        "quote": "To live is to suffer; to survive is to find some meaning in the suffering.",
        "author": "Friedrich Nietzsche"
    },
    {
        "quote": "There is but one truly serious philosophical problem, and that is suicide.",
        "author": "Albert Camus"
    },
    {
        "quote": "Man is condemned to be free.",
        "author": "Jean-Paul Sartre"
    },
    {
        "quote": "No man ever steps into the same river twice, for it is not the same river; and he is not the same man.",
        "author": "Heraclitus"
    },
    {
        "quote": "We are what we repeatedly do. Excellence, then, is not an act but a habit.",
        "author": "HAristotle"
    },
    {
        "quote": "The heaviest penalty for declining to rule is to be ruled by someone inferior to yourself.",
        "author": "Plato"
    },
    {
        "quote": "He who is not satisfied with a little, is satisfied with nothing.",
        "author": "Epicurus"
    },
    {
        "quote": "The life of man is solitary, poor, nasty, brutish, and short.",
        "author": "Thomas Hobbes"
    },
    {
        "quote": "Everything can be taken from a man but one thing: the last of the human freedoms—to choose one's attitude in any given set of circumstances.",
        "author": "Viktor Frankl"
    },
    {
        "quote": "Nature does not hurry, yet everything is accomplished.",
        "author": "Lao Tzu"
    },
    {
        "quote": "The mark of a moderate man is freedom from his own ideas.",
        "author": "Lao Tzu"
    },
    {
        "quote": "When you are content to be simply yourself and don't compare or compete, everyone will respect you.",
        "author": "Lao Tzu"
    },
    {
        "quote": "Act without expectation.",
        "author": "Lao Tzu"
    },
    {
        "quote": "Water is fluid, soft, and yielding. But water will wear away rock, which is rigid and cannot yield.",
        "author": "Lao Tzu"
    },
    {
        "quote": "All the world's a stage, and all the men and women merely players.",
        "author": "Shakespeare"
    },
    {
        "quote": "There are more things in heaven and earth, Horatio, than are dreamt of in your philosophy.",
        "author": "Shakespeare"
    },
    {
        "quote": "To thine own self be true.",
        "author": "Shakespeare"
    },
    {
        "quote": "We know what we are, but know not what we may be.",
        "author": "Shakespeare"
    },
    {
        "quote": "What's in a name? That which we call a rose by any other name would smell as sweet.",
        "author": "Shakespeare"
    },
    {
        "quote": "Some are born great, some achieve greatness, and some have greatness thrust upon them.",
        "author": "Shakespeare"
    },
    {
        "quote": "Cowards die many times before their deaths; the valiant never taste of death but once.",
        "author": "Shakespeare"
    },
    {
        "quote": "Our doubts are traitors and make us lose the good we oft might win by fearing to attempt.",
        "author": "Shakespeare"
    },
    {
        "quote": "The miserable have no other medicine but only hope.",
        "author": "Shakespeare"
    },
    {
        "quote": "I am a cage, in search of a bird.",
        "author": "Franz Kafka"
    },
    {
        "quote": "I separate myself from everyone, and if I find someone like me, I separate myself from them too.",
        "author": "Franz Kafka"
    },
     {
        "quote": "A book must be the axe for the frozen sea within us.",
        "author": "Franz Kafka"
    },
    {
        "quote": "There are countless hiding places, but only one salvation. But the possibilities of salvation are as numerous as the hiding places.",
        "author": "Franz Kafka"
    },
    {
        "quote": "Believe you can and you’re halfway there.",
        "author": "Theodore Roosevelt"
    },
    {
        "quote": "Everything you’ve ever wanted is on the other side of fear.",
        "author": "George Addair"
    },
    {
        "quote": "Teach thy tongue to say, \"I do not know,\" and thous shalt progress.",
        "author": "Maimonides"
    },
]

context = zmq.Context()

socket = context.socket(zmq.REP)
socket.bind("tcp://*:5556")

# Receives a request of 'quote' from the client

while True:

    message = socket.recv_string()

    # If message received is a string called quote then the server sends back a json quote from the array
    if message.lower() == 'quote':
        print("Received:", message)

        random_quote = random.choice(quotes)

        # Server returns dictionary into a json
        socket.send_string(
            json.dumps(random_quote)
        )
    else:
        socket.send_string(
            json.dumps({"error": "Invalid request"})
        )