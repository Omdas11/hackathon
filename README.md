# Smart Study Assistant - Vibe Code Challenge

## Vertical
Education & Personal Productivity

## Approach
The Smart Study Assistant is designed to transform static learning into a personalized, interactive experience. By integrating user context (such as prior knowledge, learning goals, and available time) with the subject matter, the assistant leverages LLMs to synthesize tailored educational pathways. This approach ensures that the difficulty level and focus areas are perfectly aligned with the learner's needs.

## Logic
The core logic resides in `assistant.py`, which uses the `google-generativeai` Python SDK. 
1. **Context Integration**: It takes two primary inputs: the 'subject' and the 'user context'.
2. **Prompt Engineering**: These inputs are structured into a specialized prompt that instructs the Gemini model to act as an expert tutor.
3. **Execution**: The script securely retrieves the API key from environment variables, initializes the model, and generates a structured response tailored to the provided context.

## Evaluation Criteria

### Code Quality
- **Modular Design**: The assistant is encapsulated in a class (`StudyAssistant`) for better maintainability and extensibility.
- **Error Handling**: Basic try-except blocks handle potential API failures or configuration issues.
- **Readability**: Follows PEP 8 standards with clear docstrings and naming conventions.

### Security
- **API Key Management**: The application strictly uses `os.environ` to retrieve the `GEMINI_API_KEY`, ensuring that sensitive credentials are never hardcoded or accidentally committed to version control.

### Efficiency
- **Minimal Dependencies**: Only relies on the essential `google-generativeai` package.
- **Direct Interaction**: Bypasses complex wrappers to interact directly with the Generative AI SDK, reducing latency and overhead.

### Testing
- **Main Block Verification**: Includes a robust `if __name__ == "__main__":` block to allow for immediate validation of the logic with sample inputs.
- **Environment Checks**: The script validates the presence of required environment variables before attempting operations.

### Google Services
- **Gemini Integration**: Deeply integrates with the Google Generative AI ecosystem using the `gemini-3.1-flash-lite-preview` model to provide state-of-the-art educational assistance.
