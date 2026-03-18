# src/utils.py

def generate_message(state, action, intensity):
    
    if intensity >= 4:
        return f"It seems you're feeling quite {state}. Let's take a moment. Try {action} to stabilize."
    
    return f"You seem {state}. A good next step could be {action}. Take it step by step."