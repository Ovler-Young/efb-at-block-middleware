from setuptools import setup, find_packages

from efb_at_block_middleware.__version__ import __version__

setup(
    name='efb-at-block-middleware',
    version=__version__,
    packages=find_packages(exclude=["*.tests", "*.tests.*", "tests.*", "tests"]),
    install_requires=[
        "ehforwarderbot",
    ],
    entry_points={
        "ehforwarderbot.middleware": "at_block.AtBlockMiddleware = efb_at_block_middleware:AtBlockMiddleware"
    },
)
