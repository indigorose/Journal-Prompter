import random
import json
from datetime import date, timedelta

''' Date logic - check if we are at the end of the month or year for the specific
    end of month/year prompts

'''
today = date.today()
tomorrow = today + timedelta(days=1)
end_of_month = tomorrow.month != today.month
end_of_year = tomorrow.year != today.year

''' Prompt logic - reading the prompt list to obtain the prompt and appending "dumping" to a json
    file '''


def get_prompt():
    with open("prompts.txt") as f:
        all_prompts = [p.strip() for p in f if p.strip()]
    try:
        with open("used_prompt.json") as f:
            used = json.load(f)
    except FileNotFoundError:
        used = []

    available = list(set(all_prompts) - set(used))

    if not available:
        raise ValueError("No prompts left!")

    prompt = random.choice(available)
    used.append(prompt)

    with open("used_prompts.json", "w") as f:
        json.dump(used, f, indent=2)

    return prompt


''' Message logic - the main function to check the date and manage the prompt automation.'''


def build_message():
    prompt = get_prompt()

    if end_of_year:
        return f"""
                Year-End Reflection 
                
                What do you want to bring into {tomorrow.year}?
                What do you want to leave behind in {today.year}?  
                """
    if end_of_month:
        return f"""
                Month-End Reflection
                
                What do you want to bring into {tomorrow.strftime('%B')}?
                What to you want to leave behind in {today.strftime('%B')}?
                """
    return prompt


message = build_message()

print("Message value:", message)

if message:
    print("Would send email with this message:")
    print(message)
else:
    print("No message triggered today.")

# TODO: update to email testing. 
