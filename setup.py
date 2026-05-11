from setuptools import setup,find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="tumor-detection",
    version="0.3",
    author="vel",
    packages=find_packages(),
    install_requires = requirements,
)
