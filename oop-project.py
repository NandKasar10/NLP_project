import nlpcloud
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("NLP_API_KEY")

if api_key is None:
    print("API key not found. Check your .env file")
    exit()


class NLPApp:

    def __init__(self):
        
        self.__database = {}
        self.__first_menu()

    def __first_menu(self):

        first_input = input("""
        Hi! how would you like to proceed ?
              1. Not a Member ? Register
              2. Already a Member ? Login
              3. Galti se aa gaye ? Exit
        """)

        if first_input == '1':
            self.__register()
            
        elif first_input == '2':
            self.__login()

        else : 
            exit()


    def __second_menu(self):

        first_input = input("""
        Hi! how would you like to proceed ?
              1. NER
              2. Language Detection
              3. Sentiment Analysis
              4. Logout
        """)

        if first_input == '1':
            self.__ner()
            
        elif first_input == '2':
            self.__language_detection()

        elif first_input == '3':
            self.__sentiment_analysis()

        else : 
            exit()




    def __register(self):

        name = input("Enter your name : " )
        email = input("Enter your email : " )
        password = input("Enter your password : " )

        if email in self.__database :
            print("Email already exists !")

        else :
            self.__database[email] = [name,password]
            print("Registration successfully completed !!!")
            print(self.__database)
            self.__first_menu()



    def __login(self):
        
        email = input("Enter your email : " )
        password = input("Enter your password : " )

        if email in self.__database :
            if self.__database[email][1] == password:
                print("Login Successfull")
                self.__second_menu()

            else :
                print("Wrong password. Try again !!!")
                self.__login()

        else : 
            print("This Email is not registered yet !!!")
            self.__first_menu()


    def __ner(self):
        para = input("Enter the paragraph : ")
        search_term = input("what would you like to search : ")

        client = nlpcloud.Client("gpt-oss-120b", api_key, gpu=True)

        response = client.entities( para, searched_entity=search_term)

        print(response)

    def __language_detection(self):
        pass

    def __sentiment_analysis(self):

        para = input("Enter your paragraph : ")

        client = nlpcloud.Client("gpt-oss-120b", api_key, gpu=True)
        response = client.sentiment(
            para,
            target="NLP Cloud"
        )

        L = []

        for data in response['scored_labels']:
            L.append(data['score'])

        index = sorted(list(enumerate(L)),key=lambda x : x[1],reverse=True)[0][0]
        
        print(response)

obj = NLPApp()