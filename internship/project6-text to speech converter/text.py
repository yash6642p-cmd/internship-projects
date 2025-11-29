import pyttsx3
speaker = pyttsx3.speak
count = 0
for i in range(0,3,1):
    speaker = pyttsx3.init()
    speaker.say("hello madmax i am your friend  ")
    speaker.runAndWait()

