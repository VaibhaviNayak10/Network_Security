'''
This file is used by setuptools to define the configuration of  project , such as its metadata , dependencies and more.
Essential part of packaging and distributing python projects.
'''

from setuptools import find_packages,setup
from typing import List

def get_requirements()->List[str]:

    """
    This function will return list of requirements
    """
    requirement_list:List[str]=[]
    try:
        with open('requirements.txt','r') as file:
            #Read lines from the file
            lines = file.readlines()
            ##Process each line
            for line in lines:
                requirement = line.strip()
                ## Ignore empty lines and -e.
                if requirement and requirement != '-e .':
                    requirement_list.append(requirement)
    except FileNotFoundError:
        print("requirement.txt file not found")

    return requirement_list

setup(
    name="Network Security",
    version="0.0.1",
    author="Vaibhavi Nayak",
    email="nayakvaibhavi.nvk@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements()
)