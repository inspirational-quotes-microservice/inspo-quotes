import zmq
import random
import json

quotes = [
    {
        "quote": "Success is the sum of small efforts repeated day in and day out.",
        "author": "Robert Collier"
    },
    {
        "quote": "The future depends on what you do today.",
        "author": "Mahatma Gandhi"
    },
    {
        "quote": "It always seems impossible until it is done.",
        "author": "Nelson Mandela"
    }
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