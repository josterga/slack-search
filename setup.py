from setuptools import setup, find_packages

setup(
    name="slack_search",
    version="0.1",
    packages=find_packages(),
    install_requires=[
        "slack_sdk>=3.26.1",
        "openai>=1.14.3",
        "faiss-cpu",
        "numpy",
        "python-dotenv"
    ],
    author="Your Name",
    description="Minimal Slack search module with optional embedding ranking.",
    keywords=["slack", "search", "embedding", "openai", "faiss"],
    python_requires=">=3.8"
)