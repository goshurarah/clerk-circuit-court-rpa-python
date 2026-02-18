"""Configuration loader for the application.

This module loads sensitive configuration values from environment variables.
"""

import os
from dotenv import load_dotenv


class Config:
    """Represents the application configuration.

    Attributes:
        email: The email address to use for login.
        password: The password to use for login.

    Raises:
        ValueError: If email or password are not set in the environment variables.
    """

    def __init__(self, email: str | None, password: str | None):
        if not email:
            raise ValueError("Email is not set in the environment variables.")
        if not password:
            raise ValueError("Password is not set in the environment variables.")

        self.email = email
        self.password = password


load_dotenv()
config = Config(email=os.environ.get("EMAIL"), password=os.environ.get("PASSWORD"))