from twilio.rest import Client
ACCOUNT_SID = "account sid"
AUTH_TOKEN = "token"
TWILIO_NUMBER = "+13192512452"
RECEIVER_NUMBER ="+917976214651"
Client = Client(ACCOUNT_SID,AUTH_TOKEN)
message = Client.messages.create(
    body = "hello i am yash medtiya and send this msg from python",
    from_ = TWILIO_NUMBER,to=RECEIVER_NUMBER)
