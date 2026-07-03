from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer, ListTrainer

def main():
    # Create a new chatbot instance
    chatbot = ChatBot('AcademicBot', 
                      logic_adapters=[
                          'chatterbot.logic.BestMatch',
                          'chatterbot.logic.TimeLogicAdapter'
                      ],
                      read_only=True)

    # Create trainers
    corpus_trainer = ChatterBotCorpusTrainer(chatbot)
    list_trainer = ListTrainer(chatbot)

    # Train chatbot on English corpus
    print("Training chatbot on English corpus...")
    corpus_trainer.train('chatterbot.corpus.english')

    # Custom FAQ Q&A pairs
    faq_data = [
        "What courses do you offer?",
        "We offer courses in computer science, mathematics, physics, chemistry, biology, and many more.",
        "How can I apply to the university?",
        "You can apply online through our university application portal or visit the admissions office.",
        "What is the deadline for application?",
        "The application deadline is typically June 30th for the fall semester.",
        "How do I apply for financial aid?",
        "You can apply for financial aid by filling out the FAFSA form and contacting the financial aid office.",
        "Where can I find academic counseling?",
        "Academic counseling is available at the student services center; you can book an appointment online.",
        "What are the library hours?",
        "The library is open Monday to Friday from 8 AM to 10 PM, and on weekends from 10 AM to 6 PM.",
        "How do I reset my student portal password?",
        "You can reset your password by clicking on 'Forgot Password' on the portal login page or contact IT support.",
        "What should I do if I miss a class?",
        "You should contact your professor and check the course syllabus for the policy on missed classes.",
        "Can I get help with my assignments?",
        "Yes, visit the tutoring center or talk to your course instructor for assistance."
    ]

    # Train chatbot on custom FAQ data
    print("Training chatbot on custom FAQ data...")
    list_trainer.train(faq_data)

    print("\nHello! I am AcademicBot. Ask me any academic queries. Type 'exit' to quit.\n")

    while True:
        try:
            user_input = input("You: ")
            if user_input.lower() in ['exit', 'quit']:
                print("AcademicBot: Goodbye! Have a great day!")
                break
            response = chatbot.get_response(user_input)
            print(f"AcademicBot: {response}")
        except (KeyboardInterrupt, EOFError):
            print("\nAcademicBot: Goodbye!")
            break

if __name__ == "__main__":
    main()
