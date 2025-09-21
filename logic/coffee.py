class Coffee:
    def __init__(self, milk):
        self.milk = milk
    
    def make_cappuccino(self, required_milk):
        if self.milk < required_milk:
            return False
        return True