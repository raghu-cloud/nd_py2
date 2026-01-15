# myproject/setup.py

from setuptools import setup, find_packages

setup(
    name="endee",
    version="0.1.2b",
    packages=find_packages(),
    install_requires=[
        # List your dependencies here
        "requests>=2.28.0",
        "numpy>=2.2.4",
        "msgpack>=1.1.0",
        "cffi>=1.17.1",
    ],
    author="Endee Labs",
    author_email="support@endee.io",
    description="Vector Database for Fast ANN Searches",
    long_description=open('README.md').read(),
    long_description_content_type="text/markdown",
    url="https://endee.io",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.6',
)
