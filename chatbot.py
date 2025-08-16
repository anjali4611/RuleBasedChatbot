# Rule-Based Chatbot with Voice + Text Input and Voice Output
import speech_recognition as sr
import pyttsx3

def speak(text):
    """Convert text to speech"""
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def listen():
    """Listen to user's voice and convert to text"""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening... 🎤 (Speak now or press Enter to type)")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source, phrase_time_limit=5)
    try:
        text = r.recognize_google(audio)
        print("You (Voice):", text)
        return text.lower()
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        print("Bot: Speech recognition service unavailable.")
        return ""

def get_user_input():
    """Choose between text or voice input"""
    choice = input("Press 'v' for voice or 't' for text: ").strip().lower()

    if choice == "v":
        return listen()
    else:
        return input("You (Text): ").lower()

def chatbot():
    print("Hello! I'm a simple chatbot. Say or type 'bye' to exit.")
    speak("Hello! I'm a simple chatbot. Say or type bye to exit.")

    while True:
        user_input = get_user_input()

        if user_input in ["hi", "hello", "hey"]:
            response = "Hello! How can I help you?"
        elif "how are you" in user_input:
            response = "I'm just a bot, but I'm doing fine! How about you?"
        elif "your name" in user_input:
            response = "I'm RuleBot, your chatbot assistant!"
        elif "bye" in user_input:
            response = "Goodbye! Have a nice day!"
            print("Bot:", response)
            speak(response)
            break
        elif user_input.strip() == "":
            response = "I didn't catch that. Please try again."
        else:
            response = "Sorry, I don't understand that."

        print("Bot:", response)
        speak(response)

if __name__ == "__main__":
    chatbot()
