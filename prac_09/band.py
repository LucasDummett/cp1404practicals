
class Band:
    """Band class"""
    def __init__(self, name):
        """Construct a Band with a name and an empty members list."""
        self.name = name
        self.members = []

    def add(self, musician):
        """Add a members name to the members list."""
        self.members.append(musician)

    def play(self):
        """Return a string for each band member, using the play method from the musician class."""
        return "\n".join(member.play() for member in self.members)

    def __str__(self):
        """Return a string representation of the band."""
        members_string = ', '.join(str(member) for member in self.members)
        return f"{self.name} ({members_string})"
