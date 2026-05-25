#! /usr/bin/env python3
import sys
import os

# Ensure the app directory is in the path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from app.controllers.main_controller import MainController

if __name__ == "__main__":
    controller = MainController()
    sys.exit(controller.run())