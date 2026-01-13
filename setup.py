"""
VCL Animation - Terminal animation with rain effects
"""
from setuptools import setup, find_packages
import os

# Read README for long description
def read_file(filename):
    filepath = os.path.join(os.path.dirname(__file__), filename)
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    return ''

setup(
    name='vcl-animation',
    version='1.0.0',
    description='High-quality terminal animation with rain effects and Synthwave colors',
    long_description=read_file('README.md'),
    long_description_content_type='text/markdown',
    author='VCL Animation Team',
    url='https://github.com/yourusername/vcl-animation',  # Update with your repo
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        'pyfiglet>=0.8.0',
    ],
    extras_require={
        'windows': ['windows-curses>=2.3.0'],
    },
    entry_points={
        'console_scripts': [
            'vcl-animation=vcl_main:main',
        ],
    },
    classifiers=[
        'Development Status :: 4 - Beta',
        'Environment :: Console :: Curses',
        'Intended Audience :: End Users/Desktop',
        'License :: OSI Approved :: MIT License',
        'Operating System :: POSIX :: Linux',
        'Operating System :: MacOS :: MacOS X',
        'Operating System :: Microsoft :: Windows',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Topic :: Artistic Software',
    ],
    python_requires='>=3.8',
)
