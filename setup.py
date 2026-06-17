from setuptools import find_packages, setup
from typing import List

HYPHEN_E_DOT = "-e ."

def get_requirements(file_path: str) -> List[str]:
    """This function will return the list of requirements"""
    requirements = []
    try:
        with open(file_path) as file_obj:
            # Using strip() removes \n, \r, and extra trailing spaces cleanly
            requirements = [req.strip() for req in file_obj.readlines()]
            
            # Remove empty strings if there are blank lines in requirements.txt
            requirements = [req for req in requirements if req]
            
            if HYPHEN_E_DOT in requirements:
                requirements.remove(HYPHEN_E_DOT)
    except FileNotFoundError:
        print(f"Warning: {file_path} not found.")
        
    return requirements

setup(
    name="ml_project",  # Pro-tip: Keep package names lowercase without spaces to avoid issues
    version="0.0.1",
    author="OMSA",
    author_email="vedanshtejwani@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt')
)