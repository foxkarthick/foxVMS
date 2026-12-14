from setuptools import setup, find_packages

setup(
    name="MaingaurdVMS",
    version="1.0.0",
    author="Tamilarasan Karthick",
    author_email="foxkarthick@foxkarthick.com",
    description="Visitor Management System",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://www.foxkarthick.com",  # Replace with your website or repository URL
    packages=find_packages(),
    include_package_data=True,  # Include templates and static files
    install_requires=open("requirements.txt").read().splitlines(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: Proprietary",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.7",
    entry_points={
        "console_scripts": [
            "maingaurdvms=main:app.run",  # Entry point to run the app
        ],
    },
)