from setuptools import setup, find_packages

setup(
    name='fileupload-bypass-tool',
    version='0.1.0',
    author='Your Name',
    author_email='your.email@example.com',
    description='A tool for bypassing file upload restrictions using various techniques.',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    url='https://github.com/yourusername/fileupload-bypass-tool',
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
    install_requires=[
        'requests',
        'PyYAML',
        'jsonschema'
    ],
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.6',
)