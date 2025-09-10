import os

def create_folders_from_list(folder_names, base_path='.'):
    """
    Create folders based on a list of folder names in the specified base directory.

    :param folder_names: List of folder names to create
    :param base_path: Path where folders will be created (default is current directory)
    """
    # Ensure base_path exists
    if not os.path.exists(base_path):
        os.makedirs(base_path)

    for folder_name in folder_names:
        # Define the path for each folder
        folder_path = os.path.join(base_path, folder_name)
        
        try:
            # Create the folder if it does not exist
            if not os.path.exists(folder_path):
                os.makedirs(folder_path)
                print(f'Folder created: {folder_path}')
            else:
                print(f'Folder already exists: {folder_path}')
        except Exception as e:
            print(f'Failed to create folder {folder_path}. Reason: {e}')

# List of folder names
folder_names = [
    "20+ Ways to Earn Money with AI Tools AI Generate Revenue",
    "10+ Major Methods to Make Money with Python Programming",
    "Full Python Programming Concepts with Examples",
    "Python OOP Learning 50+ Assignments Solution",
    "50+ Assignments with Solution Advanced Python Programming",
    "100+ Complex Python Coding exercises with Text Support",
    "100+ Intermediate Python Coding exercises with Text Support",
    "100+ Simple Python Coding Exercises with Text Support",
    "AI with Python Outstanding Projects with Solution Hints",
    "University Students 50+ Final Year Projects Full Hints",
    "50+ Web Development Projects with Python",
    "60+ Python AI Beginners Projects with Solution Hints",
    "40+ Python AI Major Projects with Solution Hints",
    "50+ Python AI Mini Projects with Solution Hints",
    "60+ Python Data Science Initial Projects with Solution Hints",
    "40+ Python Data Science Major Projects with Solution Hints",
    "50+ Python Data Science Mini Projects with Solution Hints",
    "Python Numpy Programming with Coding Exercises",
    "Python PyGame | Game Development with Coding Exercises",
    "Python Selenium Programming with Coding Exercises",
    "Python Keras Programming with Coding Exercises",
    "Python BeautifulSoup Programming with Coding Exercises",
    "Python Matplotlib Programming with Coding Exercises",
    "Python Pytorch Programming with Coding Exercises",
    "Python Scipy Programming with Coding Exercises",
    "Python Scikit learn Programming with Coding Exercises",
    "Python Django Web Applications Dev with Coding Exercises",
    "Python TensorFlow Programming with Coding Exercises",
    "Python Flask Web Applications Dev with Coding Exercises",
    "Python Excel (OpenPyXL) Programming with Coding Exercises",
    "Python Pandas Programming with Coding Exercises"
]

base_path = 'Folders/'  # Change this to your desired base path
create_folders_from_list(folder_names, base_path)
