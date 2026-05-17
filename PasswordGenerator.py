import random
import string
import argparse
import secrets

class PasswordGenerator:
    def __init__(self):
        self.lowercase = string.ascii_lowercase
        self.uppercase = string.ascii_uppercase
        self.digits = string.digits
        self.special = string.punctuation
    
    def generate_secure(self, length=16, use_uppercase=True, use_lowercase=True,
                       use_digits=True, use_special=True, exclude_ambiguous=False):
        """
        Generate a cryptographically secure password.
        
        Args:
            length (int): Password length
            use_uppercase (bool): Include uppercase letters
            use_lowercase (bool): Include lowercase letters
            use_digits (bool): Include digits
            use_special (bool): Include special characters
            exclude_ambiguous (bool): Exclude confusing characters (l,1,I,O,0)
        """
        # Character sets
        chars = ''
        if use_lowercase:
            chars += self.lowercase
        if use_uppercase:
            chars += self.uppercase
        if use_digits:
            chars += self.digits
        if use_special:
            chars += self.special
        
        if exclude_ambiguous:
            ambiguous = 'l1I0O'
            chars = ''.join(c for c in chars if c not in ambiguous)
        
        if not chars:
            raise ValueError("No character sets selected")
        
        # Use secrets module for cryptographic security
        password = ''.join(secrets.choice(chars) for _ in range(length))
        return password
    
    def generate_memorable(self, num_words=4, separator='-', digits_count=2):
        """
        Generate a memorable password using random words.
        
        Args:
            num_words (int): Number of words to use
            separator (str): Separator between words
            digits_count (int): Number of digits to append
        """
        word_list = [
            'apple', 'beach', 'cloud', 'dragon', 'eagle', 'flame', 'glory', 
            'heart', 'island', 'joker', 'kite', 'light', 'moon', 'night',
            'ocean', 'peace', 'queen', 'river', 'storm', 'thunder', 'unity',
            'victory', 'water', 'xenon', 'yellow', 'zenith'
        ]
        
        # Select random words
        words = random.sample(word_list, min(num_words, len(word_list)))
        
        # Generate password
        password = separator.join(words)
        
        # Add random digits
        if digits_count > 0:
            digits = ''.join(str(random.randint(0, 9)) for _ in range(digits_count))
            password += digits
        
        return password
    
    def check_strength(self, password):
        """Check password strength and return score (0-100)."""
        score = 0
        feedback = []
        
        # Length check
        if len(password) >= 12:
            score += 25
            feedback.append("✓ Good length (12+ characters)")
        elif len(password) >= 8:
            score += 15
            feedback.append("⚠️ Acceptable length (8-11 characters)")
        else:
            feedback.append("✗ Too short (minimum 8 characters recommended)")
        
        # Character variety checks
        has_lower = any(c.islower() for c in password)
        has_upper = any(c.isupper() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_special = any(c in string.punctuation for c in password)
        
        if has_lower and has_upper:
            score += 20
            feedback.append("✓ Has uppercase and lowercase")
        else:
            feedback.append("✗ Missing uppercase or lowercase letters")
        
        if has_digit:
            score += 25
            feedback.append("✓ Has digits")
        else:
            feedback.append("✗ Missing digits")
        
        if has_special:
            score += 30
            feedback.append("✓ Has special characters")
        else:
            feedback.append("✗ Missing special characters")
        
        return score, feedback

# Interactive CLI
def main():
    parser = argparse.ArgumentParser(description='Secure Password Generator')
    parser.add_argument('-l', '--length', type=int, default=16, 
                       help='Password length (default: 16)')
    parser.add_argument('-c', '--count', type=int, default=1,
                       help='Number of passwords to generate (default: 1)')
    parser.add_argument('--no-upper', action='store_true',
                       help='Exclude uppercase letters')
    parser.add_argument('--no-lower', action='store_true',
                       help='Exclude lowercase letters')
    parser.add_argument('--no-digits', action='store_true',
                       help='Exclude digits')
    parser.add_argument('--no-special', action='store_true',
                       help='Exclude special characters')
    parser.add_argument('-m', '--memorable', action='store_true',
                       help='Generate memorable password (word-based)')
    parser.add_argument('-w', '--words', type=int, default=4,
                       help='Number of words for memorable password')
    parser.add_argument('-s', '--strength', type=str,
                       help='Check strength of a specific password')
    
    args = parser.parse_args()
    
    pg = PasswordGenerator()
    
    # Check password strength if requested
    if args.strength:
        score, feedback = pg.check_strength(args.strength)
        print(f"\nPassword: {args.strength}")
        print(f"Strength Score: {score}/100")
        print("\nFeedback:")
        for item in feedback:
            print(f"  {item}")
        return
    
    # Generate passwords
    print(f"\n{'='*50}")
    print(f"Password Generator")
    print(f"{'='*50}\n")
    
    for i in range(args.count):
        if args.memorable:
            password = pg.generate_memorable(
                num_words=args.words,
                separator='-',
                digits_count=2
            )
            print(f"Memorable Password #{i+1}: {password}")
        else:
            password = pg.generate_secure(
                length=args.length,
                use_uppercase=not args.no_upper,
                use_lowercase=not args.no_lower,
                use_digits=not args.no_digits,
                use_special=not args.no_special,
                exclude_ambiguous=True
            )
            print(f"Password #{i+1}: {password}")
        
        # Show strength for the generated password
        if not args.memorable and args.count == 1:
            score, _ = pg.check_strength(password)
            print(f"Strength Score: {score}/100")
        print()

if __name__ == "__main__":
    main()