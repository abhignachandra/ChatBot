Steps to create uv(virtual environment) - extremely fast python package, written in rust. 

1. curl -LsSf https://astral.sh/uv/install.sh | sh
2. source $HOME/.local/bin/env
3. uv --version
4. uv venv
5. source .venv/bin/activate


Step -2 install lang chain

Since we have downloaded uv we have to use uv to download to langchain


1. uv init
2. uv add langchain

Create a test.py file import lang chain and find out the version.

Step- 3 create .env file with mistrai api key

Step -4 create requirements.txt file using api key

Step -5 uv pip install -r requirements.txt

Step -6 run using - CTRL + C
streamlit run chatmodels/chat.py --server.fileWatcherType none
