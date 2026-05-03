import os
import google.generativeai as genai

class StudyAssistant:
    """
    A dynamic, Context-Aware Study Assistant that leverages Google Generative AI
    to provide tailored educational support based on subject and user context.
    """
    def __init__(self):
        api_key = os.environ.get('GEMINI_API_KEY')
        if not api_key:
            raise ValueError("GEMINI_API_KEY environment variable is not set.")
        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-3.1-flash-lite-preview')

    def get_study_plan(self, subject, context):
        """
        Generates a personalized study plan based on the subject and user-provided context.
        """
        prompt = (
            f"You are an expert study assistant. The user wants to learn about '{subject}'.\n"
            f"User Context: {context}\n\n"
            "Provide a personalized, structured study plan and key concepts to focus on, "
            "tailored to the user's specific background and goals described in the context."
        )
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"An error occurred while generating the study plan: {str(e)}"

if __name__ == "__main__":
    # Test logic
    print("--- Smart Study Assistant Test ---")
    
    # Mock context for testing
    test_subject = "Quantum Physics"
    test_context = "I am a high school student with a strong interest in science but limited math background."
    
    # Check if API key is present before running the test
    if 'GEMINI_API_KEY' not in os.environ:
        print("Warning: GEMINI_API_KEY not found in environment. Test will likely fail if it attempts a network call.")
        # For demonstration purposes in a controlled environment, we might skip the actual call 
        # or expect an error.
    
    assistant = StudyAssistant()
    print(f"Subject: {test_subject}")
    print(f"Context: {test_context}")
    print("\nGenerating Study Plan...")
    
    # Note: This will actually call the API if the key is valid.
    plan = assistant.get_study_plan(test_subject, test_context)
    print("\n--- Resulting Study Plan ---")
    print(plan)
