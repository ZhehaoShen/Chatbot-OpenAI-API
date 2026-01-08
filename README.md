# Chatbot OpenAI API - Virtual Parisian Expert 🗼

A conversational AI chatbot powered by OpenAI's GPT-4o-mini that serves as your personal Parisian travel expert. Get intelligent answers about Paris's iconic landmarks, hidden treasures, and travel planning insights.

## 🌟 Features

- **Intelligent Conversation**: Utilizes OpenAI's chat completion API to maintain contextual conversation flow
- **Expert Knowledge**: Configured as a virtual Parisian expert specializing in city landmarks and attractions
- **Multi-turn Dialogue**: Maintains conversation history for coherent, context-aware responses
- **Travel Planning**: Answers common travel questions about distances, locations, and must-see attractions

## 📋 Prerequisites

- Python 3.7+
- OpenAI API account and API key
- `openai` Python package

## 🚀 Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/Chatbot-OpenAI-API.git
cd Chatbot-OpenAI-API
```

2. Install the required package:
```bash
pip install openai
```

3. Get your OpenAI API key from [OpenAI Platform](https://platform.openai.com/)

## ⚙️ Configuration

Open `trip-plan.py` and replace `YOUR_API_KEY_HERE` with your actual OpenAI API key:

```python
client = OpenAI(api_key='your-actual-api-key-here')
```

## 💻 Usage

Run the script:
```bash
python trip-plan.py
```

The chatbot will answer a series of pre-configured questions about Paris, such as:
- Distance between landmarks (e.g., Louvre to Eiffel Tower)
- Location information (e.g., Arc de Triomphe)
- Attraction recommendations (e.g., must-see artworks at the Louvre)

### Example Output

```
User question: How far away is the Louvre from the Eiffel Tower (in miles) if you are driving?
Assistant answer: The distance between the Louvre and the Eiffel Tower is approximately 2.5 miles (4 kilometers) when driving.

User question: Where is the Arc de Triomphe?
Assistant answer: The Arc de Triomphe is located at the center of Place Charles de Gaulle...
```

## 🔧 Customization

You can easily customize the chatbot by:

1. **Modifying the system prompt**: Change the expert persona or knowledge domain
2. **Adding new questions**: Extend the `user_qs` list with your own queries
3. **Adjusting parameters**:
   - `temperature`: Control response creativity (0.0 = deterministic, 1.0 = creative)
   - `max_completion_tokens`: Set response length limits
   - `model`: Switch to different GPT models (gpt-4, gpt-3.5-turbo, etc.)

## 📚 Project Structure

```
Chatbot-OpenAI-API/
├── README.md          # Project documentation
└── trip-plan.py       # Main chatbot script
```

## 🔐 Security Note

⚠️ **Never commit your API key to version control!** Consider using environment variables:

```python
import os
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
```

## 📝 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the issues page.

## 📧 Contact

For questions or feedback, please open an issue in this repository.

---

**Built with ❤️ using OpenAI's GPT-4o-mini**