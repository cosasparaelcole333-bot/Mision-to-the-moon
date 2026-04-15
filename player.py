class Player:
    def __init__(self, name):
        self.name = name  # Name of the player
        self.position = (0, 0)  # X, Y coordinates
        self.inventory = []  # List to store items

    def move(self, x, y):
        """Move player to a new position."""
        self.position = (x, y)
        print(f"{self.name} moved to {self.position}")

    def get_position(self):
        """Return the current position of the player."""
        return self.position

    def add_to_inventory(self, item):
        """Add an item to the player's inventory."""
        self.inventory.append(item)
        print(f"{item} added to inventory.")

    def interact(self, other_character):
        """Interact with another character."""
        print(f"{self.name} interacts with {other_character.name}")

# Example of creating a Player instance:
# player = Player('Torrentino')