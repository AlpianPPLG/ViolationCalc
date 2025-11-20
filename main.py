import sys
import os

# Add the current directory to sys.path to ensure imports work correctly
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from ui.window import MainWindow

if __name__ == "__main__":
    app = MainWindow()
    app.mainloop()
