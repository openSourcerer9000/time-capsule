#!/usr/bin/env python

"""The setup script."""

from pathlib import Path

from setuptools import setup, find_packages

ROOT = Path(__file__).parent

readme = (ROOT / 'README.rst').read_text()
history = (ROOT / 'HISTORY.rst').read_text()

requirements = []

test_requirements = ['pytest>=3', ]

setup(
    author="Sean Micek",
    author_email='seanrm100@gmail.com',
    python_requires='>=3.6',
    classifiers=[
        'Development Status :: 2 - Pre-Alpha',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: MIT License',
        'Natural Language :: English',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
    ],
    description="Minimal specification for timeseries data for the web, chunked into lightweight jsons. Provided as a Python library which interprets it into Plotly plots.",
    install_requires=requirements,
    license="MIT license",
    long_description=readme + '\n\n' + history,
    include_package_data=True,
    keywords='timecapsule',
    name='timecapsule',
    packages=find_packages(include=['timecapsule', 'timecapsule.*']),
    test_suite='tests',
    tests_require=test_requirements,
    url='https://github.com/openSourcerer9000/timecapsule',
    version='0.1.0',
    zip_safe=False,
)
