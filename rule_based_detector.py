"""
Rule-based Detection Module
Scam detection based on keywords and predefined rules
"""


class RuleBasedDetector:
    """Scam detection based on rules"""
    
    def __init__(self):
        """Initialize scam keyword list"""
        self.scam_keywords = {
            # Financial keywords
            'transfer': 2,
            'wire': 2,
            'bank account': 2,
            'payment': 1,
            'invoice': 1,
            'pin': 2,
            'password': 1,
            'credit card': 2,
            'debit card': 1,
            
            # Verification keywords
            'verify': 2,
            'confirm': 1,
            'update': 2,
            'check account': 2,
            'security': 1,
            'authentication': 2,
            'validate': 1,
            
            # Prize/reward keywords
            'congratulations': 3,
            'winner': 3,
            'prize': 2,
            'reward': 2,
            'lucky': 1,
            'won': 2,
            'claim': 2,
            'gift': 1,
            
            # Urgency keywords
            'urgent': 2,
            'immediately': 2,
            'hurry': 1,
            'quickly': 2,
            'cannot wait': 2,
            'act now': 2,
            'limited time': 2,
            
            # Suspicious links
            'click here': 2,
            'click link': 2,
            'download app': 1,
            'install software': 2,
            'visit link': 1,
            'open link': 1,
            
            # Identity spoofing
            'account manager': 1,
            'customer support': 1,
            'bank official': 2,
            'system admin': 1,
            'claim agent': 1,
        }
        
        # Decision threshold
        self.threshold = 3
    
    def detect(self, text):
        """
        Detect scam based on keywords
        
        Returns:
            {
                'is_scam': bool,
                'confidence': float (0-1),
                'keywords_found': list,
                'score': int,
                'label': str
            }
        """
        text_lower = text.lower()
        
        # Search for keywords
        keywords_found = []
        total_score = 0
        
        for keyword, score in self.scam_keywords.items():
            if keyword in text_lower:
                keywords_found.append(keyword)
                total_score += score
        
        # Determine if scam
        is_scam = total_score >= self.threshold
        
        # Calculate confidence (0-1)
        max_possible_score = sum(self.scam_keywords.values())
        confidence = min(total_score / max_possible_score, 1.0)
        
        return {
            'is_scam': is_scam,
            'confidence': confidence,
            'keywords_found': keywords_found,
            'score': total_score,
            'label': 'Scam' if is_scam else 'Not Scam'
        }
