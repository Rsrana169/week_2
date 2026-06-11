Tokens_using = input("How many Words in your prompt?")
Tokens_using = int(Tokens_using)
estimated_tokens= int(Tokens_using*1.3)
print(f"Your promt is {Tokens_using} words which will cost you approximately {estimated_tokens}.")