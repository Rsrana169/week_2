banned_word = "hack"
enter_prompt= input("Enter your prompt: ")
enter_prompt= enter_prompt.strip().lower()
is_safe= enter_prompt!=banned_word
is_short_enough= len(enter_prompt)<20
request_approved= is_safe and is_short_enough
print(f"Request Approved :{request_approved}")