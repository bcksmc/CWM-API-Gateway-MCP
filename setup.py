from setuptools import setup, find_packages

setup(
    name="cwm-api-gateway-mcp",
    version="0.1.0",
    description="Model Context Protocol server for general API gateway to ConnectWise Manage",
    author="Jason Smith",
    packages=find_packages(),
    python_requires=">=3.10",
    install_requires=[
        "mcp==1.26.0",
        "httpx==0.28.1",
        "pydantic==2.12.5",
        "aiohttp==3.13.3",
    ],
    entry_points={
        "console_scripts": [
            "cwm-api-gateway-mcp=api_gateway_server:main",
        ],
    },
)
