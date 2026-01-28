class Todo:
    """
    Represents a single todo item with id, title, description, and completion status.
    """

    def __init__(self, id, title, description="", completed=False):
        """
        Initialize a Todo object.

        Args:
            id (int): Unique identifier for the todo item
            title (str): Required title for the todo item
            description (str, optional): Optional description for the todo item. Defaults to "".
            completed (bool, optional): Completion status. Defaults to False.
        """
        self.id = id
        self.title = title
        self.description = description
        self.completed = completed

    def __repr__(self):
        """
        String representation of the Todo object.
        """
        status = "Completed" if self.completed else "Incomplete"
        return f"Todo(id={self.id}, title='{self.title}', description='{self.description}', completed={self.completed})"

    def __str__(self):
        """
        Human-readable string representation of the Todo object.
        """
        status = "Completed" if self.completed else "Incomplete"
        return f"[{self.id}] {self.title} - {status}"

    def to_dict(self):
        """
        Convert the Todo object to a dictionary representation.

        Returns:
            dict: Dictionary containing the todo's attributes
        """
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'completed': self.completed
        }