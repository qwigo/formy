from setuptools import setup, find_packages

version = '1.3.1'

LONG_DESCRIPTION = """
=======================
Formy
=======================

Python Forms Library with Jinja2 Templates based on Valley


"""

setup(
    name='formy',
    version=version,
    description="""Python Forms Library with Jinja2 Templates""",
    long_description=LONG_DESCRIPTION,
    classifiers=[
        "Programming Language :: Python",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Environment :: Web Environment",
    ],
    keywords='form,validations,schema,declarative',
    author='Brian Jinwright',
    author_email='bjinwright@qwigo.com',
    maintainer='Brian Jinwright',
    packages=find_packages(),
    url='https://github.com/capless/formy',
    license='Apache-2.0',
    install_requires=[
        'Jinja2>=3.1.2',
        'valley>=1.5.8',
        'envs>=1.4',
    ],
    include_package_data=True,
    zip_safe=False,
)
