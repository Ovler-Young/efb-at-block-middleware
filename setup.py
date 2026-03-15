from setuptools import setup, find_packages

setup(
    name='efb-at-block-middleware',
    version='0.0.1',
    packages=find_packages(exclude=["*.tests", "*.tests.*", "tests.*", "tests"]),
    install_requires=[
        "ehforwarderbot",
    ],
    entry_points={
        "ehforwarderbot.middleware": "at_block.AtBlockMiddleware = efb_at_block_middleware:AtBlockMiddleware"
    },
)
