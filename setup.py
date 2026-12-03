from setuptools import setup, find_packages

setup(
    name="clusterwhisper",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "gradio>=5.0",
        "huggingface_hub>=0.25",
        "scikit-learn>=1.4",
    ],
)
