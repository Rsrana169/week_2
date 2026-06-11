enter_prompt = input("entre prompt here")
clean_prompt= enter_prompt.strip().lower()
prompt_length= len(clean_prompt)
if prompt_length==0:
    print("Error: You cannot send an empty prompt.")
elif prompt_length>500:
    print("Error: Prompt exceeds 500 characters.")

elif "hack" in clean_prompt:
    print("Security Violation!")
else: 
    print(f"Success! Prompt sent to AI. Length: {prompt_length}")