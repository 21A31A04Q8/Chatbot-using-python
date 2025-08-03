from nltk.chat.util import Chat, reflections

# Define conversation pairs
pairs = [
    [r'hi', ['Hi there!']],
    [r'how are you', ['I am fine, thank you.']],
    [r'what is your name', ['My name is Chatbot.']],
    [r'hii|hey|hello', ['Hi there!']],
    [r'who is your boss', ['My boss is Kiran.']],
    [r'are you mad', ['Nice joke!']],
    [r'sorry', ['Machines cannot have feelings, it\'s okay.']],
    [r'what is python', ['Python is a programming language.']],
    [r'exit', ['Goodbye! Have a great day!']]
]

# Initialize chatbot
chatbot = Chat(pairs, reflections)

def main():
    print("Hi, I am Chatbot! Ask me something (type 'exit' to quit).")
    chatbot.converse()

if __name__ == "__main__":
    main()