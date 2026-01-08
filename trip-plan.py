from openai import OpenAI

client = OpenAI(api_key='YOUR_API_KEY_HERE')

conversation = [{"role": "system", "content": "You are a virtual Parisian expert, delivering valuable insights into the city's iconic landmarks and hidden treasures. You will respond intelligently to a set of common questions, providing a user-friendly and a seamless and intuitive travel planning process."}]

user_qs = ["How far away is the Louvre from the Eiffel Tower (in miles) if you are driving?", "Where is the Arc de Triomphe?", "What are the must-see artworks at the Louvre Museum?"]

for q in user_qs:
    print("User question:", q)
    user_dict = {"role": "user", "content": q}
    conversation.append(user_dict)
    response=client.chat.completions.create(
    model="gpt-4o-mini",
    messages=conversation,
    temperature=0.0,
    max_completion_tokens=100
)
    assistant_dict = {"role": "assistant", "content": response.choices[0].message.content}
    conversation.append(assistant_dict)
    print("Assistant answer:", response.choices[0].message.content, "\n")
