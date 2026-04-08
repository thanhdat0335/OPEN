"""
Sample Dataset for Training
Training data for the ML model
"""


def get_sample_training_data():
    """
    Get sample data for model training
    
    Returns:
        (texts, labels)
        - texts: list of sample text messages
        - labels: list of binary labels (0: Not Scam, 1: Scam)
    """
    
    texts = [
        # Scam samples (label = 1)
        "Congratulations! You have won 1 million dollars. Click here to claim your prize now!",
        "Verify your account immediately. Please update your personal information at this link.",
        "Your bank database has been updated. Please confirm your password to continue.",
        "URGENT! Your account is locked. Transfer 50 dollars to verify and unlock immediately.",
        "You have been selected to receive a valuable gift. Download our app and start earning!",
        "Verify your bank account: Click here to update security.",
        "Your lucky day! Win 500 million in vouchers. Transfer 10 dollars to confirm.",
        "Customer support: Unusual activity detected. Please verify your PIN now.",
        "Account manager alert: Suspicious activity found. Confirm your credit card password.",
        "Today's prize: Selected to receive iPhone 15. Click now to claim!",
        
        # Not Scam samples (label = 0)
        "Hello, today the weather is very nice.",
        "I love this book, it's very interesting.",
        "Are you okay? We can meet up this weekend.",
        "Our company is hiring new employees. Are you interested?",
        "Nice to see you again. Let's have coffee together.",
        "Today's weather forecast shows rain.",
        "I just finished my project.",
        "This weekend I'm traveling with my family.",
        "Do you want to watch a new movie?",
        "I like programming, it's very interesting.",
        "This morning's meeting went well.",
        "I just bought a new car.",
        "When will we see each other again?",
        "The weather is very cold today, wear warm clothes.",
        "I'm reading a book about history.",
    ]
    
    labels = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    
    return texts, labels
