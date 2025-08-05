
# 🧠 Society of Mind (SoM) - UserProxyAgent Integration with MCP

This repository demonstrates a human-in-the-loop agent architecture using **Microsoft AutoGen's Society of Mind (SoM)** framework. It highlights the integration of the `UserProxyAgent` in both **inner** and **outer** team configurations to facilitate user feedback and control at multiple levels of agent collaboration.

---

## 🧩 Architecture Overview

![Architecture](SOM_agent.png)

The architecture is divided into two logical SoM teams:

### 🧠 Inner Team (SocietyOfMindAgent)
This team handles information retrieval and summarization:

1. **Query Agent**: Formulates and processes user queries.
2. **User Proxy Agent**: Facilitates human-in-the-loop interaction, allowing the user to intervene or modify the process.
3. **Web Search Agent**: Interfaces with external knowledge sources via the MCP Server.
4. **Summariser Agent**: Synthesizes the collected information into a concise response.

> **MCP Server** acts as a bridge to access real-time information from sources like:
> - `Arxiv`
> - `Tavily Search`

### 🌐 Outer Team
This team handles post-processing and final presentation to the user:

1. **Query Agent 2**: Forwards the processed information for further action.
2. **User Proxy Agent 2**: Offers a second human-in-the-loop checkpoint.
3. **Language Translator Agent**: Translates the final output into the user’s preferred language.

---

## 🔁 Human-in-the-Loop (UserProxyAgent)

The system integrates the `UserProxyAgent` at **two levels**:
- **Inner Team**: Enables the user to revise or guide the query before it is passed to the web search.
- **Outer Team**: Allows user feedback before final translation, ensuring accuracy and personalization.

This structure allows **continuous user involvement**, enhancing the reliability and contextual correctness of agent responses.

---

## 🔧 Technologies Used

- 🧠 **AutoGen (Microsoft)**
- 🌐 **MCP Server**
- 📚 **Arxiv & Tavily Search APIs**

---

## 🚀 Getting Started

> 🔧 This section assumes you're using AutoGen and Python.

1. Clone the repository:
```bash
git https://github.com/adarsh666/Autogen-UserProxyAgent-in-SoM-Teams-with-MCP.git
cd Autogen-UserProxyAgent-in-SoM-Teams-with-MCP
```

2. Set up the environment:
```bash
pip install -r requirements.txt
```

3. Run the main script:
```bash
python main.py
```

---

## 🤝 Acknowledgements

- [Microsoft AutoGen](https://github.com/microsoft/autogen)
- [Tavily Search API](https://docs.tavily.com/)
- [Arxiv API](https://arxiv.org/help/api)
