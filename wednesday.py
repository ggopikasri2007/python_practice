           #question.1

# def split (sentence):
#     words=sentence.split("-")
#     print(*words,sep="\n")
# split("Emma-is-a-data-scientist")

# sentences="Emma-is-a-data-scientist"
# for i in sentences.split("-"):
#     print(i)


# using built in fuction slicing
# word="python"
# print(word[::-1])


# without using in built funtcion
# name="Python"
# reverse=""
# for i in range(len(name)-1,-1,-1):
#     reverse=reverse+name[i]
# print(reverse)
    
                                # question3
# def name(words):
#     count=0
#     for i in words:
#         if i==" " or i=='a' or i=='e' or i=='i' or  i=='o' or  i=='u' :
#              continue
#         else:
#             count=count+1
#     return count
# print(name("Hello World"))


#                                #question4
# string="python is awesome"
# result=""
# for i in string:
#     if i != " ":
#         result=result+i
# print(result)


                                # question5
def password(name):
    count=0
    for i in name:
        count=count+1
    for i in name:
        if (i=='!' or i=='@' or i=='#' or i=='$' or i=='%' or i=='^' or i=='&' or i=='*') and (count>=8):
            return " Password is strong"
    return ("Password is not strong")
print(password("my@password"))