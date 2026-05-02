# Banking FAQ Chatbot with Function-Calling
**Author:** Anam Fatima  
**Date:** May 2026

## Project Overview
This project demonstrates an LLM-powered banking assistant built with the **Gemini 2.5 Flash API**. The bot uses **Function Calling** to retrieve real-time account balances from a mock database while maintaining strict guardrails for non-banking queries.

## Features
- **Tool Use:** Integration with a Python function `get_account_balance`.
- **Reasoning:** The bot decides when to call a tool based on user intent.
- **Evaluation Pipeline:** A custom Python script to test 30+ scenarios and log accuracy.

## Technical Implementation
- **Language:** Python 3.10
- **Framework:** Google Generative AI (Gemini SDK)
- **Data Handling:** Pandas for CSV logging and evaluation.

## Evaluation Results
| Metric | Result |
| :--- | :--- |
| **Total Test Prompts** | 15 |
| **Successful Tool Invocations** | 4 |
| **Avg. Latency** | ~1.2 Seconds |
| **Correct Refusals** | 7 |

### Observations
- The model correctly identified users regardless of case (e.g., "anam" vs "Anam").
- The bot successfully ignored "out-of-scope" questions like weather and jokes.
- **Failures:** 4 prompts resulted in ERRORS, highlighting areas for prompt engineering improvements in the next version.