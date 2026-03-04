from setuptools import setup, find_packages

setup(
    name='FundEdit',
    version=1.0,
    packages=find_packages(),
    install_requires = [
        'Django==4.2.5',
        'django-mssql-backend==2.8.1',
        'mssql-django==1.3',
        'pyodbc==4.0.39',
        'pytz==2023.3.post1',
        'sqlparse==0.4.4',
        'tzdata==2023.3'
    ]
)