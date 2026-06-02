import zmq
import json

context = zmq.Context()

socket = context.socket(zmq.REQ)
socket.connect("tcp://localhost:5556")

#Client sends the string quote to server to ask for a quote
socket.send_string("quote")

message = socket.recv_string()

# Returns the message back to the client as a JSON
quote_data = json.loads(message)

print("Here is your quote from the server: ", quote_data)



